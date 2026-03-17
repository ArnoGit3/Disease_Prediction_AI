import pandas as pd
from django.shortcuts import render


def load_data():
    return pd.read_csv("../data/processed/final_dataset.csv")


def dashboard(request):

    df = load_data()
    latest = df.iloc[-1]

    context = {
        "temperature": latest["temperature"],
        "rainfall": latest["rainfall"],
        "humidity": latest["humidity"],
        "malaria": latest["malaria_incidence"]
    }

    return render(request,"dashboard.html",context)


def public_health(request):

    df = load_data()
    latest = df.iloc[-1]

    context = {
        "malaria": latest["malaria_incidence"],
        "cholera": latest["cholera_cases"],
        "dengue": latest["dengue_cases"]
    }

    return render(request,"public_health.html",context)


def disaster_dashboard(request):

    df = load_data()
    latest = df.iloc[-1]

    context = {
        "flood": latest["flood"],
        "drought": latest["drought"],
        "storm": latest["storm"]
    }

    return render(request,"disaster.html",context)


def community_dashboard(request):

    df = load_data()
    latest = df.iloc[-1]

    return render(request,"community.html",{
        "malaria": latest["malaria_incidence"]
    })


def research_dashboard(request):

    df = load_data()
    data = df.tail(10).to_dict(orient="records")

    return render(request,"research.html",{"data":data})

def predict_outbreak(request):

    import pandas as pd
    from django.shortcuts import render

    df = pd.read_csv("../data/processed/final_dataset.csv")
    latest = df.iloc[-1]

    prediction = latest["malaria_incidence"]

    return render(request, "dashboard.html", {
        "prediction": round(prediction, 2)
    })

