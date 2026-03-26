from anthropic import Anthropic
import json
from typing import Optional

from ..config import settings
from ..models import BailLocatif


class ContractService:
    """Service d'analyse de contrats avec Claude"""
    
    def __init__(self):
        self.client = Anthropic(api_key=settings.anthropic_api_key)
    
    def analyze_bail_locatif(self, text: str) -> Optional[BailLocatif]:
        """
        Analyse un bail locatif et extrait les informations structurées
        
        Args:
            text: Le texte du contrat
            
        Returns:
            BailLocatif ou None si échec
        """
        prompt = self._build_extraction_prompt(text)
        
        try:
            response = self.client.messages.create(
                model=settings.model_name,
                max_tokens=2000,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
            
            # Extraire le JSON de la réponse
            json_text = response.content[0].text
            
            # Parser et valider avec Pydantic
            data = json.loads(json_text)
            bail = BailLocatif(**data)
            
            return bail
            
        except Exception as e:
            print(f"Erreur lors de l'analyse: {e}")
            return None
    
    def _build_extraction_prompt(self, contract_text: str) -> str:
        """Construit le prompt pour Claude"""
        
        return f"""Tu es un expert en analyse de baux locatifs français.

Analyse ce bail locatif et extrais les informations suivantes au format JSON strict.

STRUCTURE JSON ATTENDUE:
{{
    "bailleur": {{
        "nom": "NOM",
        "prenom": "Prénom ou null",
        "adresse": "Adresse complète ou null",
        "role": "bailleur"
    }},
    "locataire": {{
        "nom": "NOM",
        "prenom": "Prénom ou null",
        "adresse": "Adresse complète ou null",
        "role": "locataire"
    }},
    "adresse_bien": "Adresse complète du logement",
    "type_bien": "appartement/maison/studio/etc",
    "surface": 45.5 (nombre ou null),
    "date_debut": "2024-01-15" (format YYYY-MM-DD),
    "date_fin": "2027-01-15" (format YYYY-MM-DD ou null),
    "duree_bail": "3 ans" (texte ou null),
    "loyer_mensuel": 850.00 (nombre obligatoire),
    "charges_mensuelles": 50.00 (nombre ou null),
    "depot_garantie": 850.00 (nombre ou null),
    "meuble": false (boolean),
    "animaux_autorises": true (boolean ou null),
    "clauses_particulieres": ["clause 1", "clause 2"] (liste de strings)
}}

RÈGLES IMPORTANTES:
- Réponds UNIQUEMENT avec le JSON, rien d'autre
- Pas de markdown, pas de ```json, juste le JSON pur
- Si une info n'est pas trouvée, utilise null
- Les dates doivent être au format YYYY-MM-DD
- Les montants sont des nombres décimaux

BAIL LOCATIF À ANALYSER:
{contract_text}

JSON:"""