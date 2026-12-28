#!/usr/bin/env python3
import argparse,json,secrets,string,sys
WORDS="river tiger mango silver bridge garden thunder purple window market copper jungle velvet harbor crystal meadow falcon marble sunset orchid".split()
def generate(length=20,symbols=True):
    alphabet=string.ascii_letters+string.digits+(string.punctuation if symbols else "")
    while True:
        p="".join(secrets.choice(alphabet) for _ in range(length))
        if any(c.islower() for c in p) and any(c.isupper() for c in p) and any(c.isdigit() for c in p) and (not symbols or any(c in string.punctuation for c in p)): return p
def passphrase(words=5): return "-".join(secrets.choice(WORDS) for _ in range(words))+str(secrets.randbelow(90)+10)
def main():
    a=argparse.ArgumentParser();a.add_argument("--length",type=int,default=20);a.add_argument("--count",type=int,default=5);a.add_argument("--passphrase",action="store_true");a.add_argument("--json",action="store_true");x=a.parse_args()
    out=[passphrase() if x.passphrase else generate(max(8,x.length)) for _ in range(max(1,x.count))]
    print(json.dumps(out,indent=2) if x.json else "\n".join(out));return 0
if __name__=="__main__":sys.exit(main())
