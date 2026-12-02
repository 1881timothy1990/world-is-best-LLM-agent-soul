"""Local RUUN installer. Dry-run by default. Never downloads or executes skill content."""
import argparse, json, os, shutil, sys, datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parent
START='<!-- RUUN MANAGED START -->'; END='<!-- RUUN MANAGED END -->'
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--scope',choices=['global','project'],required=True)
    p.add_argument('--project',type=Path)
    p.add_argument('--profile',choices=['core','full'],default='core')
    p.add_argument('--apply',action='store_true')
    a=p.parse_args()
    if a.scope=='project' and (a.project is None or not a.project.is_dir()): p.error('Existing --project directory required')
    home=Path.home(); codex=Path(os.environ.get('CODEX_HOME',str(home/'.codex'))).expanduser().resolve()
    target=(home if a.scope=='global' else a.project.resolve())
    skill_dir=target/'.agents/skills'; guide_dir=codex if a.scope=='global' else target
    library=guide_dir/'RUUN_LIBRARY_v16'; instructions=guide_dir/'AGENTS.md'
    if (guide_dir/'AGENTS.override.md').is_file() and (guide_dir/'AGENTS.override.md').stat().st_size: instructions=guide_dir/'AGENTS.override.md'
    entries=json.loads((ROOT/'SKILL_INDEX.json').read_text(encoding='utf-8')); core=set(json.loads((ROOT/'CORE_SKILLS.json').read_text(encoding='utf-8')))
    selected=[i for i in entries if a.profile=='full' or i['name'] in core]
    plan=[]; conflicts=[]
    def stage(src,dst):
        if dst.is_symlink() or any(p.is_symlink() for p in dst.parents):
            conflicts.append(str(dst)+' (symlink skipped)');return
        if dst.exists():
            if not dst.is_file() or src.read_bytes()!=dst.read_bytes(): conflicts.append(str(dst)+' (existing differs; preserved)')
        else: plan.append((src,dst))
    for i in entries: stage(ROOT/i['path'],library/i['path'])
    for i in selected: stage(ROOT/i['path'],skill_dir/i['name']/'SKILL.md')
    for n in ['SKILL_INDEX.md','SKILL_INDEX.json','PROJECT_KNOWLEDGE.md','SOURCES.md','CORE_SKILLS.json','CHATGPT_CUSTOM_INSTRUCTIONS.txt','CHATGPT_PROJECT_INSTRUCTIONS.txt','GLOBAL_COVERAGE.md','KNOWLEDGE_GRAPH.json','ROUTER_RULES.json','BENCHMARK_CASES.json','qa_engine.py','test_qa.py','HASH_MANIFEST.json','QA_GUIDE.md','MEGA_GUIDE.md','science_lab.py','taxonomy_ingest.py','test_mega.py','orchestrator.py','test_orchestrator.py','V12_GROUPS.json','V12_ALIASES.json','ORCHESTRATION_GUIDE.md','EXAMPLE_TASKS.json','runtime.py','test_runtime.py','EXAMPLE_QA_TASKS.json','RUNTIME_GUIDE.md','GAP_AUDIT.md','V13_GROUPS.json','mcp_server.py','test_mcp.py','release_check.py','MCP_GUIDE.md','config.mcp.example.toml','VALIDATION.json','install_ruun.py','AGENTS.md','SKILL_PATH_MIGRATION.json','knowledge_store.py','agent_runner.py','training_prepare.py','train_local_lora.py','test_unified.py','UNIFIED_GUIDE.md','MEMORY_PREFERENCE.txt','SOURCE_CANDIDATES.json','training/EXAMPLE_APPROVED.jsonl','training/EXAMPLE_HOLDOUT.jsonl','efficient_search.py','test_efficient.py','EFFICIENCY_CASES.json','EFFICIENCY_REPORT.json','EFFICIENCY_GUIDE.md','WORKFLOW_REFERENCE.md','INTEGRATIONS.json']:
        stage(ROOT/n,library/n)
    stage(ROOT/'SKILL_INDEX.md',guide_dir/'RUUN_SKILL_INDEX_v16.md')
    if instructions.is_symlink() or any(x.is_symlink() for x in instructions.parents): p.error('Instruction path contains symlink; refusing')
    old=instructions.read_text(encoding='utf-8') if instructions.exists() else ''
    if old.count(START)!=old.count(END) or old.count(START)>1 or (START in old and old.index(START)>old.index(END)): p.error('Invalid existing managed block; repair manually')
    guidance=(ROOT/'AGENTS.md').read_text(encoding='utf-8')+f'\nFull skill library: {library.as_posix()}/SKILL_INDEX.md. For a non-discovered skill read its relative SKILL.md from this library.\n'
    block=START+'\n'+guidance+END
    new=(old[:old.index(START)]+block+old[old.index(END)+len(END):]) if START in old else old.rstrip()+'\n\n'+block+'\n'
    print(json.dumps({'mode':'apply' if a.apply else 'dry-run','profile':a.profile,'selected':len(selected),'library':len(entries),'new_files':len(plan),'instructions':str(instructions),'instruction_change':new!=old,'conflicts':conflicts},ensure_ascii=False,indent=2))
    if not a.apply: return
    from qa_engine import validate
    if validate(ROOT)['status']!='PASS': p.error('Source catalogue failed validation')
    for src,dst in plan:
        dst.parent.mkdir(parents=True,exist_ok=True)
        with dst.open('xb') as f: f.write(src.read_bytes())
    if new!=old:
        guide_dir.mkdir(parents=True,exist_ok=True)
        if instructions.exists():
            suffix=datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f'); backup=instructions.with_name(instructions.name+'.ruun-backup-'+suffix); shutil.copy2(instructions,backup);print('Backup:',backup)
        tmp=instructions.with_name(instructions.name+'.ruun-tmp-'+str(os.getpid()))
        with tmp.open('x',encoding='utf-8') as f:f.write(new)
        os.replace(tmp,instructions)
    print('Local copy completed; skipped conflicts:',len(conflicts))
if __name__=='__main__': main()
