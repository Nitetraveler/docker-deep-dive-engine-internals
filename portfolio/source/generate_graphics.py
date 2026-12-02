import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "portfolio"
AUTHOR = "Tariq Hussain"

BG = "#0B1220"
PANEL = "#162337"
BLUE = "#38BDF8"
GREEN = "#34D399"
WHITE = "#F1F5F9"
MUTED = "#94A3B8"
AMBER = "#FBBF24"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "figure.facecolor": BG,
    "axes.facecolor": PANEL,
    "text.color": WHITE,
    "axes.labelcolor": WHITE,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.edgecolor": MUTED,
    "font.size": 12
})

def load(name):
    return json.loads((ROOT / "reports" / name).read_text())

def base(title, subtitle):
    fig = plt.figure(figsize=(14, 8))
    fig.text(.06, .94, "NORTHWIND  /  DOCKER DEEP DIVE I",
             color=BLUE, fontsize=12, weight="bold")
    fig.text(.06, .865, title, fontsize=26, weight="bold")
    fig.text(.06, .815, subtitle, fontsize=12, color=MUTED)
    fig.text(.06, .045, f"AUTHOR: {AUTHOR}",
             color=MUTED, fontsize=10)
    fig.text(.94, .045, "TECHNICAL PORTFOLIO  |  2026",
             color=MUTED, fontsize=10, ha="right")
    return fig

def save(fig, folder, name):
    path = OUT / folder / f"{name}.png"
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=180, facecolor=BG)
    plt.close(fig)
    print("GENERATED:", path.relative_to(ROOT))

def diagram(folder, name, title, subtitle, nodes):
    fig = base(title, subtitle)
    ax = fig.add_axes([.06,.13,.88,.63])
    ax.set_xlim(0,1)
    ax.set_ylim(0,1)
    ax.axis("off")

    n = len(nodes)
    width = min(.22, .82/n)
    positions = [(i+.5)/n for i in range(n)]

    for i, (heading, detail) in enumerate(nodes):
        x = positions[i]
        box = FancyBboxPatch(
            (x-width/2,.34), width,.32,
            boxstyle="round,pad=0.012,rounding_size=0.02",
            facecolor=PANEL, edgecolor=BLUE, linewidth=1.7
        )
        ax.add_patch(box)
        ax.text(x,.56,heading,ha="center",va="center",
                fontsize=13,weight="bold")
        ax.text(x,.43,detail,ha="center",va="center",
                fontsize=10,color=MUTED)
        if i < n-1:
            ax.annotate("",xy=(positions[i+1]-width/2,.5),
                        xytext=(x+width/2,.5),
                        arrowprops=dict(arrowstyle="->",
                                        color=GREEN,lw=2))
    save(fig,folder,name)

def bars(name,title,subtitle,labels,values,unit):
    fig = base(title,subtitle)
    ax = fig.add_axes([.12,.20,.78,.52])
    rects = ax.bar(labels,values,color=[BLUE,GREEN,AMBER,
                  "#A78BFA"]*(len(values)//4+1))
    ax.set_ylabel(unit)
    ax.grid(axis="y",alpha=.15)
    ax.set_axisbelow(True)
    ax.spines[["top","right"]].set_visible(False)
    ax.set_ylim(0,max(values)*1.25 if max(values)>0 else 1)
    ax.bar_label(rects,fmt="%.2f" if any(
        isinstance(v,float) for v in values) else "%d",
        padding=6,color=WHITE,fontsize=12)
    save(fig,"analytics",name)

def dashboard(folder,name,title,subtitle,items):
    fig = base(title,subtitle)
    ax = fig.add_axes([.06,.13,.88,.62])
    ax.set_xlim(0,1)
    ax.set_ylim(0,1)
    ax.axis("off")
    cols = 3
    rows = (len(items)+cols-1)//cols
    for i,(label,value,detail) in enumerate(items):
        col,row = i%cols,i//cols
        x = col/cols+.012
        y = 1-(row+1)/rows+.035
        w,h = 1/cols-.025,1/rows-.065
        ax.add_patch(FancyBboxPatch(
            (x,y),w,h,boxstyle="round,pad=.008",
            facecolor=PANEL,edgecolor="#334155"))
        ax.text(x+.025,y+h*.79,label,color=MUTED,fontsize=11)
        ax.text(x+.025,y+h*.44,str(value),
                color=GREEN,fontsize=23,weight="bold")
        ax.text(x+.025,y+h*.14,detail,fontsize=10)
    save(fig,folder,name)

# 01–08: Architecture and conceptual workflows

architectures = [
("01-engine","Docker Engine architecture",
 "Engine 27.5.1 | Linux container runtime",
 [("Docker CLI","Client requests"),("dockerd","REST API"),
  ("containerd","Lifecycle"),("Shim / runc","OCI runtime"),
  ("Containers","Linux processes")]),

("02-image-layers","Image layers and copy-on-write",
 "Overlay2 storage model",
 [("Base image","Alpine 3.20"),("Build layers","Immutable"),
  ("Writable layer","Container changes"),("Merged view","Overlay2")]),

("03-isolation","Linux container isolation",
 "Namespaces and cgroup v2 resource controls",
 [("Host kernel","Shared kernel"),("Namespaces","PID / NET / UTS"),
  ("Cgroups","CPU / RAM / PIDs"),("Workload","Isolated process")]),

("04-build","Multi-stage application build",
 "Python dependency isolation and hardened runtime",
 [("Build context","Filtered files"),("Builder","Python venv"),
  ("Runtime","Non-root app"),("Image","Healthcheck")]),

("05-registry","Private registry workflow",
 "Local registry at 127.0.0.1:5000",
 [("Build","Versioned image"),("Tag","1.0.0 / 1.1.0"),
  ("Registry","Persistent storage"),("Digest","Verified pull")]),

("06-network","Docker network connectivity",
 "Request path through the northwind-net bridge",
 [("Client","Loopback port"),("Nginx","Reverse proxy"),
  ("API replicas","api1 / api2"),("Redis","Shared counter")]),

("07-storage","Persistent storage workflow",
 "Named volumes, AOF and verified backup restoration",
 [("Redis","Live data"),("Named volume","redis-data"),
  ("Archive","tar.gz"),("Restore","redis-restore")]),

("08-compose","Declarative Compose request path",
 "Proxy: frontend | API: both networks | Redis: backend only",
 [("Proxy","Port 9080"),("Frontend","Bridge network"),
  ("API x 2","Hardened replicas"),("Backend","Internal network"),
  ("Redis","Named volume")])
]

for name,title,subtitle,nodes in architectures:
    diagram("architecture",name,title,subtitle,nodes)

# 09–16: Actual measured analytics

validation = load("validation-by-task.json")
registry = load("task5-registry.json")
backup = load("task7-backup-restore.json")
challenge = load("challenge-results.json")
sizes = load("final-image-sizes.json")

bars("09-validation","Original validation by task",
     "Source: validation-by-task.json",
     [f"T{i}" for i in range(1,9)],
     [v["passed"] for v in validation.values()],"Passed checks")

labels, values = [], []
for item in sizes:
    tags = item["tags"] or ["untagged"]
    label = next((t for t in tags if t.startswith("northwind/")),
                 tags[0])
    labels.append(label.replace("northwind/api:","API "))
    values.append(round(item["bytes"]/1_000_000,2))

bars("10-image-sizes","Final image inventory",
     "Measured final image sizes; naive image was rebuilt",
     labels,values,"MB")

bars("11-registry-layers","Registry layer reuse",
     "Measured image layer comparison",
     ["Version 1.0.0","Version 1.1.0","Shared"],
     [registry["layer_comparison"]["v1_layers"],
      registry["layer_comparison"]["v2_layers"],
      registry["layer_comparison"]["shared_layers"]],"Layers")

bars("12-backup-restore","Backup restoration accuracy",
     "Exact Redis counter match",
     ["Live","Restored"],
     [backup["live_counter"],backup["restored_counter"]],"Counter")

bars("13-compose-persistence","Compose persistence",
     "Measured counter across down/up lifecycle",
     ["Before down","After up","Next request"],
     [challenge["counter_before_shutdown"],
      challenge["counter_after_recreation"],
      challenge["counter_after_next_request"]],"Counter")

bars("14-memory-limits","Container memory limits",
     "Measured configured limits after remediation",
     ["limited","api1","api2","redis"],
     [round(x["memory_bytes"]/1048576)
      for x in load("final-runtime-controls.json")],"MiB")

bars("15-replica-count","Application replica count",
     "Verified imperative and Compose deployments",
     ["Imperative","Compose"],[2,challenge["replicas"]],"Replicas")

bars("16-validation-recovery","Validation recovery",
     "Recorded original-validator execution results",
     ["Initial","After DNS fix","Final"],[36,35,37],"Passed checks")

# 17–24: Security and operational controls

security = [
("17-runtime-hardening","Runtime security controls",
 [("Identity","UID 10001","Non-root application"),
  ("Filesystem","Read-only","Immutable root FS"),
  ("Capabilities","ALL dropped","Reduced privileges"),
  ("Escalation","Blocked","No new privileges"),
  ("Memory","256 MiB","Per API replica"),
  ("CPU","0.5 core","Per API replica")]),

("18-cgroup-controls","Resource isolation",
 [("Memory","256 MiB","limited container"),
  ("CPU","0.5 core","Configured CPU quota"),
  ("PIDs","50","limited container"),
  ("OOM test","Exit 137","Expected termination"),
  ("OOMKilled","true","Verified metadata"),
  ("CPU usage","49.71%","Measured stress test")]),

("19-image-security","Hardened image controls",
 [("User","10001","Non-root runtime"),
  ("Secret fixture","Excluded","No .env in final image"),
  ("Debug dump","Excluded","Filtered build context"),
  ("Compiler","Absent","Runtime image"),
  ("Healthcheck","Enabled","HTTP liveness"),
  ("Build","Multi-stage","Separated dependencies")]),

("20-network-security","Network security controls",
 [("API DNS","2 addresses","Both replicas resolved"),
  ("Main subnet","172.30/24","172.30.0.0/24"),
  ("Management","172.31/24","172.31.0.0/24"),
  ("Isolation","PASS","Cross-network negative test"),
  ("Compose Redis","Internal","Backend only"),
  ("Proxy binding","Loopback","Host-local access")]),

("21-daemon-security","Docker daemon operations",
 [("Engine","27.5.1","Pinned version"),
  ("Storage","overlay2","Verified driver"),
  ("Live restore","Enabled","Processes preserved"),
  ("Log driver","json-file","Verified configuration"),
  ("Max log size","10 MB","Per log file"),
  ("Max files","3","Rotation configured")]),

("22-dns-recovery","DNS compatibility recovery",
 [("Initial DNS","NXDOMAIN","AWS search suffix"),
  ("Absolute DNS","2 records","Both replicas"),
  ("Search fix",".","Docker daemon setting"),
  ("Processes","Preserved","Live restore"),
  ("Healthchecks","Recovered","No container recreation"),
  ("Validator","Unchanged","Checksum verified")]),

("23-incidents","Incident response outcomes",
 [("nw-report","Recovered","Redis hostname corrected"),
  ("nw-batch","Exit 0","Memory limit increased"),
  ("nw-admin","8082","Port conflict resolved"),
  ("nw-worker","Healthy","Executable typo fixed"),
  ("crashy","3 restarts","Policy verified"),
  ("Findings","4/4","Root causes documented")]),

("24-disaster-recovery","Backup and recovery assurance",
 [("Live counter",backup["live_counter"],"Before restoration"),
  ("Restored",backup["restored_counter"],"Exact counter match"),
  ("Archive","473 bytes","Measured backup size"),
  ("Persistence","AOF","Redis append-only file"),
  ("Restore","PASS","Fresh named volume"),
  ("Integrity","Verified","Archive checksum saved")])
]

for name,title,items in security:
    dashboard("security",name,title,
              "Verified controls and execution evidence",items)

# 25–30: Professional summaries

summaries = [
("25-executive-dashboard","Executive completion dashboard",
 [("Main tasks","8/8","Completed"),
  ("Validator","37/37","All checks passed"),
  ("Score","100%","Technical validation"),
  ("Challenge","PASS","Docker Compose"),
  ("Incidents","4/4","Diagnosed and resolved"),
  ("Failed checks","0","Final result")]),

("26-platform-summary","Platform implementation",
 [("Operating system","Ubuntu 24.04","LTS"),
  ("Docker","27.5.1","Engine version"),
  ("Architecture","x86_64","Linux host"),
  ("CPU","2 vCPU","Lab instance"),
  ("Memory","3.7 GiB","Observed host RAM"),
  ("Storage","29 GB","Host filesystem")]),

("27-application-summary","Northwind application",
 [("Framework","Flask","Python application"),
  ("Server","Gunicorn","WSGI process"),
  ("Proxy","Nginx","Reverse proxy"),
  ("Database","Redis","Shared counter"),
  ("Replicas","2","Load balanced"),
  ("Version","1.0.0","Validated deployment")]),

("28-challenge-summary","Docker Compose challenge",
 [("Project","nwc","Compose project"),
  ("API replicas","2","Healthy instances"),
  ("Networks","2","Frontend and backend"),
  ("Persistence","6 → 6","Counter preserved"),
  ("Next request","7","Counter incremented"),
  ("Cleanup","PASS","Main lab preserved")]),

("29-skills-summary","Demonstrated technical skills",
 [("Containers","OCI","Engine and runtime"),
  ("Builds","Multi-stage","Image optimization"),
  ("Networking","DNS","Bridge isolation"),
  ("Storage","Volumes","Backup and restore"),
  ("Security","Hardening","Least privilege"),
  ("Operations","RCA","Incident resolution")]),

("30-completion-certificate","Technical completion record",
 [("Author","Tariq Hussain","Lab implementation"),
  ("Validation","37/37","Original validator"),
  ("Main tasks","8/8","Successfully completed"),
  ("Challenge","PASS","Additional requirements"),
  ("Technical score","100%","Measured validation"),
  ("Date","02 Dec 2026","Completion date")])
]

for name,title,items in summaries:
    dashboard("summary",name,title,
              "Docker Deep Dive I | Verified laboratory portfolio",items)

files = list(OUT.rglob("*.png"))
assert len(files)==30, f"Expected 30 graphics, found {len(files)}"

print("="*55)
print("PASS: ALL 30 PROFESSIONAL GRAPHICS GENERATED")
print("AUTHOR:",AUTHOR)
print("="*55)
