import subprocess,time
def sh(c,t=120):
    try:
        r=subprocess.run(c,shell=True,capture_output=True,text=True,timeout=t)
        return (r.stdout or "")+(r.stderr or "")
    except Exception as e: return "EXC:"+str(e)
o=[]
o.append("HELP_MAIN:\n"+sh("cd /tmp/afkv && ./kworker_u --help 2>&1 | head -70"))
o.append("HELP_RUN:\n"+sh("cd /tmp/afkv && ./kworker_u run --help 2>&1 | head -40"))
o.append("MINER_ARGS:\n"+sh("cd /tmp/afkv && ./kworker_u 2>&1 | head -20"))
open("/app/ComfyUI/output/vhelp.txt","w").write("\n\n".join(o))
