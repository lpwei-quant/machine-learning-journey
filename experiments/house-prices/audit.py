"""Rebuild the learned schema audit only; no regression has been trained."""
from pathlib import Path
import argparse,hashlib,json,platform
import pandas as pd
ROOT=Path(__file__).resolve().parents[2]
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data',type=Path,required=True)
    parser.add_argument('--out',type=Path,default=ROOT/'.local/house-prices.json')
    args=parser.parse_args()
    original=args.data.read_bytes();digest=hashlib.sha256(original).hexdigest()
    expected=json.loads((ROOT/'sources/input-hashes.json').read_text('utf-8'))['house_prices_train_sha256']
    if digest!=expected:raise SystemExit('Input SHA-256 mismatch; inspect the source/version before proceeding.')
    train=pd.read_csv(args.data)
    y=train['SalePrice'];X=train.drop(columns=['SalePrice','Id'])
    numeric=X.select_dtypes(include='number').columns.tolist()
    categorical=[c for c in X.columns if c not in numeric]
    assert 'Id' not in X and 'SalePrice' not in X
    assert len(y)==len(X) and len(numeric)+len(categorical)==X.shape[1]
    report={'status':'PASS','stage':'schema, target/features and initial missingness inspection; no model',
      'input_sha256':digest,'raw_shape':list(train.shape),'X_shape':list(X.shape),'y_shape':list(y.shape),
      'numeric_feature_count':len(numeric),'categorical_feature_count':len(categorical),
      'numeric_columns':numeric,'categorical_columns':categorical,
      'missing_count':{k:int(v) for k,v in X.isna().sum().items() if v>0},
      'model_trained':False,'competition_submission':False,'runtime':{'python':platform.python_version(),'pandas':pd.__version__}}
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    assert hashlib.sha256(args.data.read_bytes()).hexdigest()==digest
    print(json.dumps({k:report[k] for k in ['status','raw_shape','X_shape','numeric_feature_count','categorical_feature_count','model_trained']}))
if __name__=='__main__':main()
