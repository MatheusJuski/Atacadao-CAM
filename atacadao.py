import cv2
import time
import threading
from ultralytics import YOLO
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

monitoramento_pausado = False

def aplicar_para_vaga():
    global monitoramento_pausado
    monitoramento_pausado = True

    print("\nCelular detectado! Aplicando terror psicológico laboral...")
    
    opcoes = webdriver.EdgeOptions()
    opcoes.add_experimental_option("detach", True) 
    
    # Modo Stealth (Anti-Captcha)
    opcoes.add_experimental_option("excludeSwitches", ["enable-automation"])
    opcoes.add_experimental_option('useAutomationExtension', False)
    opcoes.add_argument("--disable-blink-features=AutomationControlled")
    opcoes.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    driver = webdriver.Edge(options=opcoes)
    
    driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
        "source": """
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            })
        """
    })
    
    try:
        urls_do_desespero = [
            "https://www.google.com/search?q=trabalhe+conosco+atacadão+vagas",
            "https://www.google.com/search?q=vagas+operador+de+caixa+assaí+atacadista",
            "https://br.linkedin.com/jobs",
            "https://www.infojobs.com.br"
        ]
        
        # Abre a primeira URL na aba principal
        driver.get(urls_do_desespero[0])
        time.sleep(1)
        
       
        for url in urls_do_desespero[1:]:
            driver.switch_to.new_window('tab')
            driver.get(url)
            time.sleep(1.5)
            
        print("Enxurrada de abas concluída! Missão cumprida.")
            
        print("To de zoio ein... Pode fechar o navegador quando quiser voltar a ser monitorado!")
        
        while True:
            try:
                if len(driver.window_handles) == 0:
                    break
                time.sleep(1)
            except Exception:
                break
                
    except Exception as e:
        print(f"Algum erro inesperado aconteceu na automação: {e}")
    finally:
        print("Navegador fechado! Preparando para reativar a detecção...")
        try:
            driver.quit() 
        except:
            pass
        
        time.sleep(3)
        monitoramento_pausado = False 

def main():
    global monitoramento_pausado
    
    print("Iniciando o sistema de monitoramento contínuo...")
    modelo = YOLO('yolov8n.pt') 

    cap = cv2.VideoCapture(0)
    print("\nCâmera ativada. (Aperte 'q' na janela da câmera para sair)")

    while True:
        sucesso, frame = cap.read()
        if not sucesso:
            break
            
        # Só roda a Inteligência Artificial se NÃO estiver com o navegador aberto
        if not monitoramento_pausado:
            resultados = modelo(frame, stream=True, verbose=False)
            celular_na_tela = False
            
            for r in resultados:
                caixas = r.boxes
                for caixa in caixas:
                    classe_id = int(caixa.cls[0])
                    if classe_id == 67: # ID 67 = celular
                        celular_na_tela = True
                        break
            
            if celular_na_tela:
                threading.Thread(target=aplicar_para_vaga, daemon=True).start()
                
        else:
            cv2.putText(frame, "MANDANDO CURRICULO...", (30, 50), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
            
        cv2.imshow('Inspetor', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
            
    cap.release()
    cv2.destroyAllWindows()
    print("Sistema de monitoramento encerrado.")

if __name__ == "__main__":
    main()