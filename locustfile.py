import random
from locust import HttpUser, task, between

class ChurnApiUser(HttpUser):
    # Simula um tempo de "pensamento" do usuário entre 1 e 3 segundos
    wait_time = between(1, 3)

    # Payload 1: Cliente com alta probabilidade de ficar (Baixo Risco)
    payload_cliente_feliz = {
        "Gender": "Female", 
        "Senior_Citizen": "No",
        "Partner": "Yes",
        "Dependents": "Yes",
        "Tenure_Months": 72, 
        "Phone_Service": "Yes",
        "Multiple_Lines": "Yes",
        "Internet_Service": "Fiber optic",
        "Online_Security": "Yes",
        "Online_Backup": "Yes",
        "Device_Protection": "Yes",
        "Tech_Support": "Yes",
        "Streaming_TV": "Yes",
        "Streaming_Movies": "Yes",
        "Contract": "Two year",
        "Paperless_Billing": "Yes",
        "Payment_Method": "Credit card (automatic)",
        "Monthly_Charges": 110.0, 
        "Total_Charges": 8000.0 
    }
    
    # Payload 2: Cliente com alta probabilidade de Churn (Alto Risco)
    payload_cliente_risco = {
        "Gender": "Male", 
        "Senior_Citizen": "No", 
        "Partner": "No",
        "Dependents": "No",
        "Tenure_Months": 1, 
        "Phone_Service": "Yes",
        "Multiple_Lines": "No",
        "Internet_Service": "Fiber optic",
        "Online_Security": "No",
        "Online_Backup": "No",
        "Device_Protection": "No",
        "Tech_Support": "No",
        "Streaming_TV": "Yes",
        "Streaming_Movies": "Yes",
        "Contract": "Month-to-month",
        "Paperless_Billing": "Yes",
        "Payment_Method": "Electronic check",
        "Monthly_Charges": 90.5, 
        "Total_Charges": 90.5 
    }

    @task
    def predict_churn(self):
        """
        Envia uma requisição POST para o endpoint de predição.
        Seleciona aleatoriamente entre um cliente de risco e um cliente seguro.
        """
        payload = random.choice([self.payload_cliente_feliz, self.payload_cliente_risco])
        
        with self.client.post("/predict", json=payload, catch_response=True, name="/predict") as response:
            if response.status_code == 200:
                response.success()
            else:
                # É útil incluir a resposta no erro para depuração
                response.failure(f"Status code: {response.status_code}, Response: {response.text}")