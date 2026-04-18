from flask import Flask, request, jsonify
import random # Pour simuler l'analyse en attendant le modèle réel

app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict_billet():
    # 1. Vérifier si un fichier est présent dans la requête
    if 'image' not in request.files:
        return jsonify({"error": "Veuillez charger une image de billet"}), 400
    
    file = request.files['image']
    
    # --- SIMULATION DE DÉTECTION DE DEVISE ---
    # Ici, on simule si le billet est bien un XAF ou une autre devise (Euro, Dollar...)
    est_du_xaf = random.choice([True, True, False]) # Simule une détection (plus souvent vrai)

    if not est_du_xaf:
        return jsonify({
            "status": "Erreur",
            "message": "Cette API fonctionne uniquement avec la devise XAF (Franc CFA)."
        }), 400

    # --- SIMULATION DE L'ANALYSE D'IMAGE (Uniquement pour XAF) ---
    score_authenticite = random.uniform(0.5, 0.99) 
    score_faux = 1 - score_authenticite
    
    if score_authenticite > 0.8:
        return jsonify({
            "devise": "XAF",
            "resultat": "Billet Authentique",
            "certitude": f"{round(score_authenticite * 100, 2)}%",
            "analyse_visuelle": {
                "filigrane": "Détecté (Portrait BEAC)",
                "fil_securite": "Conforme",
                "micro-impressions": "Net d'origine"
            }
        }), 200
    else:
        return jsonify({
            "devise": "XAF",
            "resultat": "Contrefaçon suspectée",
            "certitude": f"{round(score_faux * 100, 2)}%",
            "message": "L'image ne présente pas les caractéristiques de sécurité standards du XAF."
        }), 200

if __name__ == '__main__':
    app.run(debug=True)