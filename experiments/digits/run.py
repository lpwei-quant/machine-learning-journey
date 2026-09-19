"""Reproduce the learned digits workflow; do not tune against its test set."""
from pathlib import Path
import argparse,hashlib,json,os,platform
ROOT=Path(__file__).resolve().parents[2]
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'.cache/matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import sklearn
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score,confusion_matrix,classification_report

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=ROOT/'.local/digits')
    args=parser.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    digits=load_digits()
    X=digits.images.reshape(len(digits.images),-1)
    ids=np.arange(len(X))
    X_train,X_test,y_train,y_test,id_train,id_test=train_test_split(X,digits.target,ids,test_size=.5,shuffle=False)
    model=SVC(gamma=.001)
    model.fit(X_train,y_train)
    predicted=model.predict(X_test)
    cm=confusion_matrix(y_test,predicted,labels=np.arange(10))
    mask=(y_test==3)&(predicted==8)
    assert not set(id_train)&set(id_test)
    assert cm.sum()==len(y_test)
    assert int(mask.sum())==int(cm[3,8])
    assert np.array_equal(X[0].reshape(8,8),digits.images[0])
    assert int(cm.trace())==int((y_test==predicted).sum())
    report={'status':'PASS','scope':'fixed learned configuration; no tuning or model improvement',
      'dataset':'sklearn.datasets.load_digits; 8x8 images (not MNIST)',
      'dataset_sha256':hashlib.sha256(X.tobytes()+digits.target.tobytes()).hexdigest(),
      'config':{'kernel':'rbf','C':1.0,'gamma':.001,'test_size':.5,'shuffle':False},
      'shapes':{'X':list(X.shape),'X_train':list(X_train.shape),'X_test':list(X_test.shape)},
      'correct':int((y_test==predicted).sum()),'test_samples':len(y_test),'accuracy':float(accuracy_score(y_test,predicted)),
      'true_3_pred_8':int(mask.sum()),'error_dataset_indices':id_test[mask].tolist(),
      'classification_report':classification_report(y_test,predicted,output_dict=True,zero_division=0),
      'runtime':{'python':platform.python_version(),'scikit_learn':sklearn.__version__,'numpy':np.__version__}}
    (args.out/'summary.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    np.savetxt(args.out/'confusion-matrix.csv',cm,delimiter=',',fmt='%d',header=','.join(map(str,range(10))),comments='')
    fig,ax=plt.subplots(figsize=(6.5,5.5),layout='constrained')
    ax.imshow(cm,cmap='Blues',vmin=0)
    for i in range(10):
        for j in range(10):ax.text(j,i,str(cm[i,j]),ha='center',va='center',fontsize=8,color='white' if cm[i,j]>55 else '#263D57')
    ax.set(xticks=range(10),yticks=range(10),xlabel='Predicted label',ylabel='True label',title=f'Digits: {report["correct"]}/{len(y_test)} correct')
    fig.savefig(args.out/'confusion-matrix.png',dpi=180);plt.close(fig)
    count=int(mask.sum());fig,axes=plt.subplots(1,max(1,count),figsize=(max(3,1.8*count),2.3),squeeze=False,layout='constrained')
    for ax,original in zip(axes.flat,id_test[mask]):
        ax.imshow(digits.images[original],cmap='gray_r',vmin=0,vmax=16)
        ax.set_title(f'Index {original}\nTrue 3, predicted 8',fontsize=9);ax.axis('off')
    if count==0:axes.flat[0].text(.5,.5,'No 3 -> 8 errors',ha='center');axes.flat[0].axis('off')
    fig.savefig(args.out/'errors-3-to-8.png',dpi=180);plt.close(fig)
    print(json.dumps({k:report[k] for k in ['status','correct','test_samples','accuracy','true_3_pred_8']}))
if __name__=='__main__':main()
