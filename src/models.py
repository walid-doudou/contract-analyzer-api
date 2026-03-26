from pydantic import BaseModel, Field
from datetime import date
from typing import Optional


class ContractParty(BaseModel):
    """Une partie prenante du contrat"""
    nom: str
    prenom: Optional[str] = None
    adresse: Optional[str] = None
    role: str  # "bailleur" ou "locataire"


class BailLocatif(BaseModel):
    """Modèle pour un bail locatif"""
    
    # Parties
    bailleur: ContractParty
    locataire: ContractParty
    
    # Bien loué
    adresse_bien: str = Field(description="Adresse du logement loué")
    type_bien: str = Field(description="Appartement, maison, studio, etc.")
    surface: Optional[float] = Field(None, description="Surface en m²")
    
    # Dates
    date_debut: date = Field(description="Date de début du bail")
    date_fin: Optional[date] = Field(None, description="Date de fin si bail à durée déterminée")
    duree_bail: Optional[str] = Field(None, description="Ex: '3 ans', 'durée indéterminée'")
    
    # Financier
    loyer_mensuel: float = Field(description="Loyer mensuel hors charges en €")
    charges_mensuelles: Optional[float] = Field(None, description="Charges mensuelles en €")
    depot_garantie: Optional[float] = Field(None, description="Dépôt de garantie en €")
    
    # Clauses importantes
    meuble: bool = Field(default=False, description="Logement meublé ou non")
    animaux_autorises: Optional[bool] = None
    clauses_particulieres: list[str] = Field(
        default_factory=list,
        description="Autres clauses importantes"
    )


class AnalyzeResponse(BaseModel):
    """Réponse de l'API d'analyse"""
    success: bool
    bail: Optional[BailLocatif] = None
    error: Optional[str] = None
    raw_text: Optional[str] = None  # Pour debug