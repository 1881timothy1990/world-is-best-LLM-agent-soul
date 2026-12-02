"""Opt-in offline LoRA training on a licensed, local safetensors causal language model. No network or automated deployment."""
import argparse,json,os,math,random
from pathlib import Path
from training_prepare import load_rows

def inspect(train,holdout):
    tr,ts=load_rows(train);va,vs=load_rows(holdout)
    if len(tr)<10 or len(va)<3 or ts&vs:raise ValueError('At least 10 training and 3 holdout examples; no exact normalized prompt overlap')
    for path in (train,holdout):
        for line in Path(path).read_text(encoding='utf8').splitlines():
            if line.strip() and 'requires human approval' in json.loads(line)['reviewed_by'].casefold():raise ValueError('Demonstration rows require real human review')
    return tr,va

def run(a):
    train,holdout=inspect(a.train,a.holdout)
    if not a.model.is_dir() or not (a.model/'config.json').is_file() or not list(a.model.glob('*.safetensors')):raise ValueError('Existing local model with config.json and safetensors required')
    if a.output.exists():raise ValueError('Output directory already exists')
    if not 1<=a.steps<=200 or not 128<=a.max_length<=2048:raise ValueError('Invalid training budget')
    if not a.execute:return {'status':'PREVIEW','training_rows':len(train),'holdout_rows':len(holdout),'steps':a.steps,'model':str(a.model),'training':'NOT RUN'}
    if not a.license_confirmed:raise ValueError('Confirm model and dataset licenses and permission before executing')
    os.environ['HF_HUB_OFFLINE']='1';os.environ['TRANSFORMERS_OFFLINE']='1';os.environ['HF_DATASETS_OFFLINE']='1'
    import torch
    from transformers import AutoTokenizer,AutoModelForCausalLM
    from peft import LoraConfig,get_peft_model
    if not torch.cuda.is_available():raise RuntimeError('CUDA GPU required by this bounded training profile')
    torch.manual_seed(42);random.seed(42)
    tok=AutoTokenizer.from_pretrained(a.model,local_files_only=True,trust_remote_code=False)
    if not tok.chat_template:raise ValueError('Model must include reviewed chat template')
    def encode(row):
        m=row['messages'];prefix=tok.apply_chat_template(m[:1],tokenize=True,add_generation_prompt=True);full=tok.apply_chat_template(m,tokenize=True,add_generation_prompt=False)
        if not isinstance(prefix,list) or not isinstance(full,list) or full[:len(prefix)]!=prefix or not len(prefix)<len(full)<=a.max_length:raise ValueError('Incompatible template or length; curate data first')
        x=torch.tensor([full],device='cuda');y=x.clone();y[:,:len(prefix)]=-100;return x,y
    tr=[encode(r) for r in train];va=[encode(r) for r in holdout]
    model=AutoModelForCausalLM.from_pretrained(a.model,local_files_only=True,trust_remote_code=False,use_safetensors=True,torch_dtype=torch.float32).to('cuda')
    model=get_peft_model(model,LoraConfig(r=8,lora_alpha=16,lora_dropout=0.05,target_modules='all-linear',task_type='CAUSAL_LM'))
    def evaluate():
        model.eval()
        with torch.no_grad():values=[model(input_ids=x,labels=y).loss.item() for x,y in va]
        value=sum(values)/len(values)
        if not math.isfinite(value):raise RuntimeError('Non-finite evaluation loss')
        return value
    before=evaluate();opt=torch.optim.AdamW((p for p in model.parameters() if p.requires_grad),lr=2e-4);model.train()
    for _ in range(a.steps):
        x,y=random.choice(tr);opt.zero_grad();loss=model(input_ids=x,labels=y).loss
        if not torch.isfinite(loss):raise RuntimeError('Non-finite training loss')
        loss.backward();torch.nn.utils.clip_grad_norm_(model.parameters(),1.0);opt.step()
    after=evaluate();a.output.mkdir(parents=True,exist_ok=False);model.save_pretrained(a.output,safe_serialization=True)
    result={'status':'TRAINED_LOCAL_ADAPTER','steps':a.steps,'holdout_loss_before':before,'holdout_loss_after':after,'scope':'loss on provided held-out examples, not general intelligence or ChatGPT model improvement'}
    (a.output/'training_report.json').write_text(json.dumps(result,indent=2),encoding='utf8');return result

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--model',type=Path,required=True);p.add_argument('--train',type=Path,required=True);p.add_argument('--holdout',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--steps',type=int,default=40);p.add_argument('--max-length',type=int,default=1024);p.add_argument('--execute',action='store_true');p.add_argument('--license-confirmed',action='store_true');a=p.parse_args();print(json.dumps(run(a),indent=2))
if __name__=='__main__':main()
