from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .models import AnalyzeResponse
from .services.contract_service import ContractService

app = FastAPI(
    title="Contract Analyzer API",
    description="Analyse de baux locatifs avec IA",
    version="0.1.0"
)

# CORS (pour tester depuis le front plus tard)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Instance du service
contract_service = ContractService()


@app.get("/")
def root():
    """Health check"""
    return {"status": "ok", "message": "Contract Analyzer API"}


@app.post("/analyze/bail", response_model=AnalyzeResponse)
async def analyze_bail(file: UploadFile = File(...)):
    """
    Analyse un bail locatif
    
    - Accepte: PDF, TXT (pour l'instant juste TXT)
    - Retourne: Informations structurées du bail
    """
    
    # Pour l'instant on gère que du texte brut
    if not file.filename.endswith('.txt'):
        raise HTTPException(
            status_code=400,
            detail="Pour l'instant, seuls les fichiers .txt sont supportés"
        )
    
    try:
        # Lire le contenu
        content = await file.read()
        text = content.decode('utf-8')
        
        # Analyser avec Claude
        bail = contract_service.analyze_bail_locatif(text)
        
        if bail is None:
            return AnalyzeResponse(
                success=False,
                error="Échec de l'analyse du contrat"
            )
        
        return AnalyzeResponse(
            success=True,
            bail=bail
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors de l'analyse: {str(e)}"
        )