import re, pandas as pd
from difflib import SequenceMatcher

def tokenize_ingredients(raw_text):
    if pd.isna(raw_text) or str(raw_text).strip()=='': return []
    cleaned=[]
    for t in str(raw_text).split(','):
        t=t.strip().upper()
        t=re.sub(r'\s*\d+[\.,]?\d*\s*%','',t)
        t=re.sub(r'[^A-Z0-9\s\-\/]','',t).strip()
        if len(t)>=2: cleaned.append(t)
    return cleaned

def find_ingredient(inci_name, ing_db, threshold=0.85):
    n=str(inci_name).strip().upper()
    ex=ing_db[ing_db['inci_name']==n]
    if not ex.empty: return _row_to_dict(ex.iloc[0])
    br,brow=0.0,None
    for _,row in ing_db.iterrows():
        r=SequenceMatcher(None,n,str(row['inci_name'])).ratio()
        if r>br: br,brow=r,row
    if br>=threshold and brow is not None:
        res=_row_to_dict(brow); res['matched_by']='fuzzy'
        res['similarity']=round(br,3); return res
    return None

def _row_to_dict(row):
    return {
        'inci_name'         :str(row.get('inci_name','')),
        'category'          :str(row.get('category','')),
        'function'          :str(row.get('function','Unknown')),
        'irritation_risk'   :str(row.get('irritation_risk','Unknown')),
        'suitable_skin_type':str(row.get('suitable_skin_type','All')),
        'risk_reason'       :str(row.get('risk_reason','-')),
        'eu_restricted'     :bool(row.get('eu_restricted',False)),
        'allergen_flag'     :bool(row.get('allergen_flag',False)),
        'matched_by'        :'exact'}

def process_product_ingredients(ingredients_str, ing_db):
    results=[]
    for token in tokenize_ingredients(ingredients_str):
        found=find_ingredient(token,ing_db)
        if found is None:
            results.append({'inci_name':token,'function':'Unknown',
                'irritation_risk':'Unknown','suitable_skin_type':'Unknown',
                'risk_reason':'Tidak ditemukan dalam database',
                'eu_restricted':False,'allergen_flag':False,
                'status':'not_found','category':''})
        else:
            found['status']='found'; results.append(found)
    return results
