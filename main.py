import joblib
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd

# emplacement du modèle
nom_modele = "model_energy_consumption.pkl"
path_to_model = "data/" + nom_modele

model = joblib.load(path_to_model)
#print(model)



app = FastAPI()

# Définir un schéma d'entrée (Pydantic)
class InputData(BaseModel):
    type: str
    var_quality: float
    var_process: float
    var_dim1: float
    var_dim2: float



@app.get("/")
def root():
    return {"message":"Prévision consommation process"}

@app.get("/concat/")
async def concat_chaines(ch1: str, ch2: str):
    return {"resultat": ch1 + ch2}


@app.post("/predict")
def predict(input:InputData):
    df_input = pd.DataFrame([input.dict()])
    valeur_predite = model.predict(df_input)
    return {"prediction":float(valeur_predite[0])}