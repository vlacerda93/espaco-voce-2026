import os
import firebase_admin
from firebase_admin import credentials, auth
from dotenv import load_dotenv

# Carrega variáveis do .env
load_dotenv()

print("🔍 LOADING auth_manager_debug.py")

# Inicializa o Firebase Admin (O Cofre do Blue Team) - COM DEBUG TOTAL
def initialize_firebase():
    """Inicializa o app do Firebase Admin se ainda não foi inicializado."""
    try:
        firebase_admin.get_app()
        print("🔄 Firebase Admin já inicializado.")
    except ValueError:
        service_account_path = os.getenv("FIREBASE_SERVICE_ACCOUNT_PATH")
        print(f"🔍 Service Account path from .env: '{service_account_path}'")
        
        exists = os.path.exists(service_account_path) if service_account_path else False
        print(f"📁 File exists? {exists}")
        
        if service_account_path and exists:
            cred = credentials.Certificate(service_account_path)
            firebase_admin.initialize_app(cred)
            print("🛡️ Firebase Admin inicializado com sucesso: " + service_account_path)
        else:
            print(f"❌ ERRO CRÍTICO: Service Account '{service_account_path}' não encontrado ou .env vazio!")
            print("💡 Fix: Edite .env com FIREBASE_SERVICE_ACCOUNT_PATH=FireBase/espaco-voce-firebase-adminsdk.json")
            return False
        return True

# Chama na importação do módulo
initialize_firebase_status = initialize_firebase()

print(f"🔍 Firebase init status: {initialize_firebase_status}")

def verify_google_token(id_token: str):
    """
    Valida o login do usuário usando o Token de ID enviado pelo frontend.
    Retorna os dados do usuário decodificados (uid, email, name) ou None em caso de erro.
    """
    print(f"🔍 VERIFY TOKEN called with len(id_token) = {len(id_token)}")
    try:
        decoded_token = auth.verify_id_token(id_token)
        print(f"✅ Token validado para o usuário: {decoded_token.get('email')}")
        return decoded_token
    except auth.ExpiredIdTokenError:
        print("❌ Erro: O Token do Google expirou.")
        return {"error": "Token expirado. Por favor, faça login novamente."}
    except auth.InvalidIdTokenError:
        print("❌ Erro: Token do Google inválido.")
        return {"error": "Token de autenticação inválido."}
    except Exception as e:
        print(f"❌ Erro crítico de Autenticação: {type(e).__name__}: {e}")
        return {"error": f"Falha na verificação: {str(e)}"}

if __name__ == "__main__":
    print("Módulo de Autenticação Debug Ativo.")