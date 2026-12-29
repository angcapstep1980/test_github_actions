from flask import Flask, request, render_template
from flask_cors import cross_origin
import pickle
import os

app = Flask(__name__)

# preparo il classificatore addestrato deserializzando il file
cur_dir = os.path.dirname(__file__)
ppn = pickle.load(open(os.path.join(cur_dir, 'pkl_objects/perceptron.pkl'), 'rb'))

# preparo l'insieme di test X_test_std e i risultati attesi y_test
from sklearn import datasets
import numpy as np
iris = datasets.load_iris()
X = iris.data[:, [2, 3]]
y = iris.target
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=0)
from sklearn.preprocessing import StandardScaler
sc = StandardScaler()
sc.fit(X_train)
X_test_std = sc.transform(X_test)
risultati_attesi = list(iris.target_names) 

@app.route('/')
@cross_origin()
def index():
    tabella=[]
    cont=0     
    for i, j in X_test:
        cod_ris_atteso = y_test[cont]
        riga={'lunghezza':i,'larghezza':j, \
              'risultato':risultati_attesi[cod_ris_atteso],'record':cont}
        tabella.append(riga)
        cont=cont+1         
    return render_template('index.html', output=tabella)
	
@app.route('/results', methods=['GET'])
@cross_origin()
def results():
    if request.method == 'GET':
        record=int(request.args.get('record',''))
        return render_template('result.html', \
                               output=\
                               str(risultati_attesi[ppn.predict(X_test_std)[record]]))
		
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8085)		