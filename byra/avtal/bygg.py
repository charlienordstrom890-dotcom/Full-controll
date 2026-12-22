"""Bygger det ifyllbara avtalet. Kör: python3 bygg.py"""
import fitz,json,subprocess,tempfile,pathlib
H=pathlib.Path(__file__).parent;T=tempfile.mkdtemp()
print('marginal till sidfot (px):',subprocess.check_output(['node',H/'bygg.js',T],text=True).strip())
d=fitz.open(T+'/a.pdf');s=.75
for f in json.load(open(T+'/f.json')):
    w=fitz.Widget();w.field_name=f['n'];w.rect=fitz.Rect(f['x']*s,f['y']*s+(0 if f['k'] else 1),(f['x']+f['w'])*s,(f['y']+f['h'])*s-(0 if f['k'] else 1))
    if f['k']: w.field_type=fitz.PDF_WIDGET_TYPE_CHECKBOX;w.field_value=False
    else: w.field_type=fitz.PDF_WIDGET_TYPE_TEXT;w.text_fontsize=10.5;w.text_font='Helv'
    d[f['i']].add_widget(w)
d.save(H/'Fullt-Hus-kundavtal.pdf',garbage=3,deflate=True);print(len(d),'sidor')
