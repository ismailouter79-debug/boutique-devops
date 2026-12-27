from flask import Flask, jsonify, render_template

app = Flask(__name__)

REMISE = 50
PRODUITS = [
    {"nom": "Casque audio", "prix": 400},
    {"nom": "Montre connectée", "prix": 600},
    {"nom": "Sac à dos", "prix": 250},
]


def prix_solde(prix, remise=REMISE):
    if prix < 0 or not 0 <= remise <= 100:
        raise ValueError("Prix ou remise invalide")
    return round(prix * (100 - remise) / 100, 2)


def liste_produits():
    return [{**p, "solde": prix_solde(p["prix"])} for p in PRODUITS]


@app.route("/")
def accueil():
    return render_template("boutique.html", produits=liste_produits(), remise=REMISE)


@app.route("/api/produits")
def api_produits():
    return jsonify(liste_produits())


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
