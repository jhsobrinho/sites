# -*- coding: utf-8 -*-
# Extrai todas as strings EN do i18n_dict para gerar patch FR.
import i18n_dict, json

out = []
def walk(d):
    for k, v in d.items():
        if isinstance(v, dict):
            if "en" in v and "fr" not in v:
                out.append(v["en"])
            else:
                walk(v)

for name in ["HOME_T", "POST_T", "META_T", "BLOGIDX_T", "LP_T"]:
    walk(getattr(i18n_dict, name))

# dedup preservando ordem
seen = set()
uniq = [x for x in out if not (x in seen or seen.add(x))]
with open("_fr_en_list.json", "w", encoding="utf-8") as f:
    json.dump(uniq, f, ensure_ascii=False, indent=0)
print("strings EN a traduzir:", len(uniq))
