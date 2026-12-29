#!/usr/bin/env python3
import sys, json, subprocess, os
fp = 'Applied_AI_for_Engineering_Curriculum- update with duration.xlsx'
if not os.path.exists(fp):
    print(json.dumps({'error':'file not found','path':fp}))
    sys.exit(0)
try:
    import pandas as pd
except Exception:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--user', 'pandas', 'openpyxl'])
    import pandas as pd
try:
    xls = pd.ExcelFile(fp)
    out = {'sheets': []}
    for name in xls.sheet_names:
        df = pd.read_excel(xls, sheet_name=name, engine='openpyxl')
        nrows = int(df.shape[0])
        ncols = int(df.shape[1])
        cols = [str(c) for c in df.columns.tolist()]
        preview = df.head(8).fillna('').to_dict(orient='records')
        out['sheets'].append({'name': name, 'nrows': nrows, 'ncols': ncols, 'columns': cols, 'preview': preview})
    print(json.dumps(out))
except Exception as e:
    print(json.dumps({'error': str(e)}))
