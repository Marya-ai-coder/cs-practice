paths = ["docs/report.PDF", "notes.txt", "docs/img/logo.png", "Makefile"]

def count_by_extension(paths: list[str]) -> dict[str, int]:
    
    test = []
    r = {}
    
    for i in paths:
        test.append(i.split('.'))
    for i in test:
        try:
            r[i[1].lower()]  = r.get(i[1].lower(),0) + 1
        except:
            i.append('')        
            r[i[1]]  = r.get(i[1],0) + 1
        
    return r

print(count_by_extension(paths))
