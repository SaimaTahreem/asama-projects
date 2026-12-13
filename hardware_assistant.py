# My Hardware Assistant - Problem 2


import platform, shutil, subprocess

print("Hardware Assistant - Ask me about your laptop")
print("Try: How much RAM? / CPU? / Disk? / GPU? / Battery?")
print("Type exit to stop")
print("-------------------------------------------")


ALLOWED = {
    "lscpu": ["lscpu"],
    "free": ["free", "-h"],
    "lsblk": ["lsblk", "-o", "NAME,SIZE,TYPE,MODEL"],
    "lspci": ["lspci"],
    "dmidecode": ["dmidecode", "-t", "memory"],
}

def safe_run(name):
    if name not in ALLOWED:
        return None
    if shutil.which(ALLOWED[name][0]) is None:
        return None
    try:
        out = subprocess.run(ALLOWED[name], capture_output=True, text=True, timeout=5)
        return out.stdout
    except:
        return None

def get_ram():
    out = safe_run("free")
    if out:
        return "From check (free):\n" + out
    try:
        import psutil
        m = psutil.virtual_memory()
        total = round(m.total / (1024**3), 1)
        free_gb = round(m.available / (1024**3), 1)
        return f"You have {total} GB RAM total, {free_gb} GB free now."
    except:
        return "I don't know - RAM info not available. I won't guess."

def get_cpu():
    out = safe_run("lscpu")
    if out:
        for line in out.splitlines():
            if "Model name" in line:
                return "CPU: " + line.split(":")[1].strip()
        return out[:500]
    return f"CPU: {platform.processor() or platform.machine()} on {platform.system()}. Full details need Linux lscpu."

def get_disk():
    out = safe_run("lsblk")
    if out:
        return "Disks (lsblk):\n" + out
    total, used, free = shutil.disk_usage("/")
    return f"Main disk: {round(total/(1024**3),1)} GB total, {round(used/(1024**3),1)} GB used, {round(free/(1024**3),1)} GB free. Is it SSD NVMe? I don't know from this check, I won't guess."

def get_gpu():
    out = safe_run("lspci")
    if out:
        gpus = [l for l in out.splitlines() if "VGA" in l or "3D" in l or "Display" in l]
        if gpus:
            return "GPU found:\n" + "\n".join(gpus)
        return "No GPU found in lspci."
    return "I don't know - GPU needs lspci on Linux. I won't guess."

def get_battery():
    try:
        import psutil
        b = psutil.sensors_battery()
        if b:
            return f"Battery: {round(b.percent)}% - {'Charging' if b.power_plugged else 'Not charging'}"
    except:
        pass
    return "I don't know - battery info not available. I won't guess."

last_topic = "hardware"

while True:
    q = input("\nYou: ").lower().strip()
    if q in ["exit", "quit", "bye"]:
        print("Assistant: Bye!")
        break
    if q == "":
        continue
    if q.startswith("and what about"):
        q = q.replace("and what about", "")
        print("(follow-up understood)")

    if "ram" in q or "memory" in q:
        last_topic = "RAM"
        print("\nAssistant:", get_ram())
        if "add" in q or "upgrade" in q or "more" in q:
            print("Can you add more? To know max, I need dmidecode which needs root. Without that, I say I don't know max. I won't guess 64GB.")
    elif "cpu" in q or "processor" in q:
        last_topic = "CPU"
        print("\nAssistant:", get_cpu())
    elif "disk" in q or "ssd" in q or "storage" in q or "nvme" in q:
        last_topic = "Disk"
        print("\nAssistant:", get_disk())
    elif "gpu" in q or "graphics" in q:
        last_topic = "GPU"
        print("\nAssistant:", get_gpu())
    elif "battery" in q:
        last_topic = "Battery"
        print("\nAssistant:", get_battery())
    else:
        print("\nAssistant: I don't know that one. I can answer RAM, CPU, Disk, GPU, Battery. I won't guess other specs.")