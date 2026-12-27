import pytest

from app import app, prix_solde


@pytest.fixture
def client():
    return app.test_client()


def test_prix_solde():
    assert prix_solde(400) == 200
    assert prix_solde(250) == 125


@pytest.mark.parametrize("prix, remise", [(-1, 50), (100, -5), (100, 150)])
def test_prix_solde_invalide(prix, remise):
    with pytest.raises(ValueError):
        prix_solde(prix, remise)


def test_accueil(client):
    reponse = client.get("/")
    assert reponse.status_code == 200
    assert "SOLDES FLASH" in reponse.get_data(as_text=True)


def test_api_produits(client):
    reponse = client.get("/api/produits")
    assert reponse.status_code == 200
    assert len(reponse.get_json()) == 3


def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}
