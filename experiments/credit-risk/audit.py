"""Replay existing notebook audits; keep the input unchanged and export aggregates."""
from pathlib import Path
import argparse,hashlib,json,platform
import pandas as pd
ROOT=Path(__file__).resolve().parents[2]
TARGET='SeriousDlqin2yrs';UTIL='RevolvingUtilizationOfUnsecuredLines'
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data',type=Path,required=True)
    parser.add_argument('--out',type=Path,default=ROOT/'.local/credit-risk.json')
    args=parser.parse_args();digest=hashlib.sha256(args.data.read_bytes()).hexdigest()
    expected=json.loads((ROOT/'sources/input-hashes.json').read_text('utf-8'))['credit_risk_train_sha256']
    if digest!=expected:raise SystemExit('Input SHA-256 mismatch; inspect the source/version before proceeding.')
    raw=pd.read_csv(args.data)
    id_unique=bool(raw['Unnamed: 0'].is_unique)
    id_row_number=bool((raw['Unnamed: 0'].to_numpy()==raw.index.to_numpy()+1).all())
    df=raw.drop(columns=['Unnamed: 0'])
    assert id_unique and id_row_number and set(df[TARGET].unique())=={0,1}
    income_missing=df.MonthlyIncome.isna()
    groups={}
    for label,mask in [('missing',income_missing),('observed',~income_missing)]:
        block=df.loc[mask]
        groups[label]={'count':len(block),'target_rate':float(block[TARGET].mean()),
          'debt_ratio_median':float(block.DebtRatio.median()),'debt_ratio_mean':float(block.DebtRatio.mean())}
    report={'status':'PASS','stage':'Data Audit; no cleaning, imputation, feature selection or training',
      'input_sha256':digest,'raw_shape':list(raw.shape),'shape_after_id_removal':list(df.shape),
      'row_number_unique':id_unique,'row_number_matches_sequence':id_row_number,
      'target_positive_count':int(df[TARGET].sum()),'target_positive_rate':float(df[TARGET].mean()),
      'missing':{k:{'count':int(v),'rate':float(v/len(df))} for k,v in df.isna().sum().items() if v>0},
      'age_zero_count':int((df.age==0).sum()),
      'late_90_days_special_counts':{str(v):int((df.NumberOfTimes90DaysLate==v).sum()) for v in [96,98]},
      'income_groups':groups,
      'observed_minus_missing_target_pp':100*(groups['observed']['target_rate']-groups['missing']['target_rate']),
      'utilization':{'max':float(df[UTIL].max()),'thresholds':{str(v):{'count':int((df[UTIL]>v).sum()),'rate':float((df[UTIL]>v).mean())} for v in [1,10,100,1000,2000]},
        'quantiles':{str(k):float(v) for k,v in df[UTIL].quantile([.95,.99,.999]).items()}},
      'data_modified':False,'model_trained':False,'runtime':{'python':platform.python_version(),'pandas':pd.__version__}}
    assert sum(g['count'] for g in groups.values())==len(df)
    assert hashlib.sha256(args.data.read_bytes()).hexdigest()==digest
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:report[k] for k in ['status','raw_shape','target_positive_rate','missing','utilization']},indent=2))
if __name__=='__main__':main()
