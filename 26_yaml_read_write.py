import yaml
d={'a':1,'b':2}
with open('out.yaml','w') as f:
    yaml.safe_dump(d,f)
with open('out.yaml') as f:
    print(yaml.safe_load(f))