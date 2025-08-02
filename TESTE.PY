from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 🚀 Inicia o navegador
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://sistema.ssw.inf.br/bin/ssw0422")
print("🌐 Página acessada.")
time.sleep(3)

# 🔄 Tenta logar persistindo até conseguir
max_tentativas_login = 15
login_realizado = False

for tentativa in range(max_tentativas_login):
    frames_login = driver.find_elements(By.TAG_NAME, "frame") + driver.find_elements(By.TAG_NAME, "iframe")
    print(f"🔁 Tentativa de login {tentativa + 1}/{max_tentativas_login} | {len(frames_login)} frames detectados")

    for i, frame in enumerate(frames_login):
        try:
            driver.switch_to.default_content()
            driver.switch_to.frame(frame)
            print(f"🧪 Verificando frame {i} para login...")

            campo_f1 = driver.find_elements(By.NAME, "f1")
            campo_f3 = driver.find_elements(By.NAME, "f3")
            campo_f4 = driver.find_elements(By.NAME, "f4")

            if campo_f1 and campo_f3 and campo_f4:
                campo_f1[0].clear()
                campo_f1[0].send_keys("RO3")
                campo_f3[0].clear()
                campo_f3[0].send_keys("pbaliben")
                campo_f4[0].clear()
                campo_f4[0].send_keys("PBALIBEN")
                time.sleep(1)

                driver.switch_to.default_content()
                driver.execute_script("ajaxEnvia('A', 0);")
                print(f"✅ Login solicitado via JavaScript na tentativa {tentativa + 1}")
                login_realizado = True
                break
        except Exception as e:
            print(f"⚠️ Frame {i} falhou: {type(e).__name__}")
    
    if login_realizado:
        break
    time.sleep(1.5)

if not login_realizado:
    print("❌ Não foi possível realizar o login após todas as tentativas.")
    driver.quit()
    exit()

# ⏳ Aguarda redirecionamento pós-login
print("⏳ Aguardando carregamento da página principal...")
time.sleep(6)
driver.save_screenshot("login_finalizado.png")

# ✅ Após o login, prossiga com sua lógica (aba CTRC, consulta, etc.)
print("🏁 Login concluído com sucesso. Pronto para acessar a aba 'Situação do CTRC'.")
