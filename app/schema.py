from pydantic import BaseModel, Field

class HeartInput(BaseModel):
    Age: int = Field(..., description="Age in years")
    Sex: int = Field(..., description="Sex (1 = male; 0 = female)")
    ChestPain: str = Field(..., description="Chest pain type (typical, atypical, nonanginal, asymptomatic)")
    RestBP: int = Field(..., description="Resting blood pressure (in mm Hg)")
    Chol: int = Field(..., description="Serum cholesterol in mg/dl")
    Fbs: int = Field(..., description="Fasting blood sugar > 120 mg/dl (1 = true; 0 = false)")
    RestECG: int = Field(..., description="Resting electrocardiographic results")
    MaxHR: int = Field(..., description="Maximum heart rate achieved")
    ExAng: int = Field(..., description="Exercise induced angina (1 = yes; 0 = no)")
    Oldpeak: float = Field(..., description="ST depression induced by exercise relative to rest")
    Slope: int = Field(..., description="The slope of the peak exercise ST segment")
    Ca: float = Field(..., description="Number of major vessels colored by flourosopy (0-3)")
    Thal: str = Field(..., description="Thalassemia (normal, fixed, reversable)")
