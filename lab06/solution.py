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

def deepest_path(paths: list[str]) -> str:

    test = []
    count = [[i,i.count('/')] for i in paths if i.count('/')> 0]
    if len(count) != 0:
        max_count = max(count, key=lambda x : x[1])
    
        return max_count[0]
    else:
        return ''


def human_size(n_bytes: int) -> str:

#n_bytes = 5 * 1024 * 1024

    ed = ['Б','КБ','МБ','ГБ','ГБ']

    i = 0

    while n_bytes - 1024 > 0:
        i += 1
        n_bytes = n_bytes / 1024

    return f"{n_bytes} {ed[i]}"



