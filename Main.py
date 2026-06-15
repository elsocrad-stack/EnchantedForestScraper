import requests#may need to be installed
from bs4 import BeautifulSoup#may need to be installed
import time

head = {"User-Agent":"Mozilla/5.0 (Linux; Android 11; BOOX) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/[Chrome Version] Mobile Safari/537.36"}

url = "https://www.wired.com/"

class GonkForge:
    def __init__(self):
        self.links = []
        self.acount = {}
        
    def scrape(self, url, head):
        self.res = requests.get(url, headers=head)
        self.status = self.res.status_code
        self.s = BeautifulSoup(self.res.content, 'html.parser')
        self.out = self.s.prettify()

 
        if "<title>" in str(self.out):
             fhf, self.rest = str(self.out).split("<title>",1)
             self.title, vh = self.rest.split("</title>",1)
        else:
             self.title = "unknown"
 
        self.acount["title"] = self.title

        if "<h1>" in str(self.out):
             fgfg, self.rest = str(self.out).split("<h1>",1)
             self.heading, gjv = self.rest.split("</h1>",1)
        else:
             self.heading = self.title
 
        self.acount["heading"] = self.heading
        self.acount["url"] = url

 

        if "href=" in str(self.out):
              fhvg, self.rest = str(self.out).split("href=",1)
              self.link, guvy = self.rest.split(">",1)
              self.links.append(self.link)
    
              nkh, self.l, fhc = self.links[0].split('"',2)
              self.acount["toplink"] = self.l
        else:
            self.acount["toplink"] = None
        return self.acount
        
        
    def crawl(self, runs, url, headers, t=0.1, errors=False):
       try:
        titles = {}
       
        print(f"Scanning {url}...")
        meta = self.scrape(url, headers)
        self.base = meta["toplink"]
        titles[url]["scannumber"] = 0
        titles[url] = meta
       
        for i in range(runs):
          try:
             print(f"Scanning {self.base}...")
             meta = self.scrape(self.base, headers)["toplink"]
             self.base = meta["toplink"]
             titles[url]["scannumber"] = i+1
             titles[url] = meta
             time.sleep(t)
          except:
              if errors:
                raise RuntimeError(f"GonkForge cannot crawl a NoneType 'Top Link'.")
              else:
                print("Failed to crawl without a URL")
        return titles
       except:
           print('Failed, try another start URL.')
           return("):")
           
class Wizard():
    def __init__(self):
        
        print("Trained Wizard")
    def timestamp(backup):
        tim = time.time()
        tim = time.ctime(tim)
        weekday, mon5h, monthday, clock, year = tim.split()
        hours, minutes, seconds = clock.split(":")
        return {"hours":hours, "minutes":minutes}
        
        
    def at(self, t, url, head):
        print(self.timestamp())
        dh = []
        for i in t:
            h,m = i.split(":")
        dh.append({"hour":h, "minute":m})
        while True:
            clock = self.timestamp()
            for i in dh:
                if i["hour"] == clock['hours'] and i["minute"] == clock["minutes"]:
                    print("Task Running...")
                    print(GonkForge().scrape(url=url, head=head))
            time.sleep(60)
            



