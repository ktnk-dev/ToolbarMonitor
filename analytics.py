import subprocess
import psutil

class Icons:
    # OK = 66*4
    OK = 73*4 + 2
    WARN = 73*4 + 2
    ERROR = 73*4 + 2
    # ERROR = 58*4 + 1
    # WARN = 19*4 + 1
    # ERROR = 54*4 + 3
    
class Result:
    text: str
    icon: int
    def __init__(self, text: str, i: int) -> None:
        self.text = text
        self.icon = i
    def __str__(self) -> str:
        return self.text

class Analytics: 
    @staticmethod
    def all() -> list[Result]:
        return [
            Analytics.cpu(), 
            # Analytics.ram(), 
            Analytics.ping()
        ]
        
        
    @staticmethod
    def ram() -> Result:
        mm = psutil.virtual_memory()
        # u = round(mm.available//1024//1024/1024, 3)
        TL = {
            60: Icons.OK,
            80: Icons.WARN,
            1000000: Icons.ERROR
        }
        for target, icon in TL.items():
            if mm.percent <= target: 
                return Result(f'RAM {mm.percent}%', icon)
    
    @staticmethod
    def cpu() -> Result:
        u = psutil.cpu_percent(interval=0.2)
        TL = {
            60: Icons.OK,
            80: Icons.WARN,
            1000: Icons.ERROR
        }
        for target, icon in TL.items():
            if u <= target: 
                return Result(f'CPU {u}%', icon)
            

    @staticmethod
    def ping(host: str = '1.1.1.1', timeout: int = 300) -> Result:
        TL = {
            50: Icons.OK,
            150: Icons.WARN,
            999999: Icons.ERROR
        }
        try:
            v = int(str(subprocess.check_output(['ping', host, '-n', '1', '-w', str(timeout)])).split('\\n')[2].split('time=')[1].split('ms')[0])
            for target, icon in TL.items():
                if v <= target: return Result(f'Ping {v}ms', icon)
        except: pass
        return Result('Ping 999ms',Icons.ERROR)
        