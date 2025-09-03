#!/usr/bin/env python3
"""
Infinite Flow - Módulo de Execução Local
========================================

Este módulo permite executar a aplicação Infinite Flow localmente.
Inclui todas as dependências necessárias e configurações para execução.

Autor: Manus AI
Data: 08/08/2025
Versão: 1.0
"""

import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

class InfiniteFlowLauncher:
    """Classe para gerenciar a execução da aplicação Infinite Flow."""
    
    def __init__(self):
        self.project_path = Path(__file__).parent / "infinite-flow-project" / "infinite-flow-final"
        self.src_path = self.project_path / "src"
        self.run_file = self.project_path / "run.py"
        self.port = 5011
        self.host = "127.0.0.1"
        
    def check_dependencies(self):
        """Verifica se as dependências estão instaladas."""
        required_packages = [
            'flask',
            'flask-sqlalchemy',
            'flask-login',
            'werkzeug'
        ]
        
        missing_packages = []
        
        for package in required_packages:
            try:
                __import__(package.replace('-', '_'))
            except ImportError:
                missing_packages.append(package)
        
        return missing_packages
    
    def install_dependencies(self, packages):
        """Instala as dependências necessárias."""
        print("Instalando dependências necessárias...")
        for package in packages:
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "install", package])
                print(f"✅ {package} instalado com sucesso")
            except subprocess.CalledProcessError:
                print(f"❌ Erro ao instalar {package}")
                return False
        return True
    
    def setup_project_structure(self):
        """Configura a estrutura do projeto se necessário."""
        if not self.project_path.exists():
            print("❌ Diretório do projeto não encontrado!")
            print(f"Esperado em: {self.project_path}")
            return False
            
        if not self.run_file.exists():
            print("Criando arquivo run.py...")
            run_content = '''import os
import sys

# Adiciona o diretório raiz do projeto ao sys.path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), 'src'))
sys.path.insert(0, project_root)

from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5011)
'''
            with open(self.run_file, 'w', encoding='utf-8') as f:
                f.write(run_content)
        
        return True
    
    def start_application(self):
        """Inicia a aplicação Flask."""
        print(f"Iniciando Infinite Flow na porta {self.port}...")
        print(f"URL: http://{self.host}:{self.port}")
        print("\nCredenciais de acesso:")
        print("Usuário: admin")
        print("Senha: admin123")
        print("\n" + "="*50)
        print("Pressione Ctrl+C para parar a aplicação")
        print("="*50 + "\n")
        
        # Muda para o diretório do projeto
        os.chdir(self.project_path)
        
        # Inicia a aplicação
        try:
            subprocess.run([sys.executable, "run.py"], check=True)
        except KeyboardInterrupt:
            print("\n\n🛑 Aplicação interrompida pelo usuário")
        except subprocess.CalledProcessError as e:
            print(f"❌ Erro ao executar a aplicação: {e}")
            return False
        
        return True
    
    def open_browser(self):
        """Abre o navegador automaticamente."""
        url = f"http://{self.host}:{self.port}"
        print(f"Abrindo navegador em {url}...")
        time.sleep(2)  # Aguarda a aplicação iniciar
        webbrowser.open(url)
    
    def run(self, open_browser=True):
        """Executa o launcher completo."""
        print("🚀 Infinite Flow Launcher")
        print("=" * 30)
        
        # Verifica dependências
        missing = self.check_dependencies()
        if missing:
            print(f"Dependências em falta: {', '.join(missing)}")
            if not self.install_dependencies(missing):
                print("❌ Falha na instalação das dependências")
                return False
        else:
            print("✅ Todas as dependências estão instaladas")
        
        # Configura estrutura do projeto
        if not self.setup_project_structure():
            return False
        
        print("✅ Estrutura do projeto configurada")
        
        # Abre navegador se solicitado
        if open_browser:
            import threading
            browser_thread = threading.Thread(target=self.open_browser)
            browser_thread.daemon = True
            browser_thread.start()
        
        # Inicia aplicação
        return self.start_application()

def main():
    """Função principal do módulo."""
    launcher = InfiniteFlowLauncher()
    
    # Verifica argumentos da linha de comando
    open_browser = "--no-browser" not in sys.argv
    
    try:
        success = launcher.run(open_browser=open_browser)
        if not success:
            sys.exit(1)
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

