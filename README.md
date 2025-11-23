# 📉 Stress Testing & Bottleneck Analysis: Churn Prediction API

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Container-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Locust](https://img.shields.io/badge/Locust-Load%20Testing-212121?style=for-the-badge&logo=locust&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

## 💼 Visão Geral e Narrativa Profissional

> **"Não basta o modelo ser preciso, ele precisa ser escalável."**

Neste projeto de **MLOps (Machine Learning Operations)**, fui além do treinamento do modelo e foquei na **resiliência em produção**. O objetivo foi simular um cenário de ataque ou pico de acesso (Black Friday, campanhas de marketing) na API de Previsão de Churn para responder a uma pergunta crítica de negócio: *"Quantos usuários simultâneos nossa infraestrutura suporta antes de degradar a experiência do cliente?"*

Utilizando **Locust** para geração de tráfego e **Docker Stats** para observabilidade, identifiquei o ponto exato de quebra e a natureza do gargalo da aplicação.

---

## 🛠️ Tech Stack

*   **Locust:** Framework Python para testes de carga distribuídos.
*   **Docker:** Para isolamento da aplicação e controle de recursos.
*   **FastAPI (Backend):** A API alvo (desenvolvida no Projeto churn-api disponivel em meu repositorio).
*   **Git/GitHub:** Versionamento e documentação.

---

## 📊 Relatório de Análise de Performance

### 1. O Cenário de Teste
*   **Tipo de Teste:** Stress Test (Teste de Estresse).
*   **Carga:** Ramp-up gradual até **500 usuários simultâneos**.
*   **Taxa de Criação (Spawn Rate):** 50 usuários/segundo.
*   **Payload:** Variação aleatória entre clientes de "Alto Risco" e "Baixo Risco" para forçar caminhos diferentes no modelo.

### 2. Evidência Visual: A Saturação

O gráfico abaixo conta a história da performance. Observe o momento exato em que a API não consegue mais processar novas requisições.

![Gráfico Locust](IMG/grafico_locust.png)
*Legenda: A linha **Verde (RPS)** estabiliza em ~15 req/s (o teto da capacidade), enquanto as linhas **Roxa/Amarela (Latência)** sobem verticalmente, atingindo inaceitáveis 35 segundos de espera.*

### 3. Diagnóstico de Gargalo (Root Cause Analysis)

Para entender *por que* a API ficou lenta, monitorei o container em tempo real. A comparação abaixo é conclusiva:

| Estado | CPU % | Memória % | Diagnóstico |
| :--- | :--- | :--- | :--- |
| **Ocioso (Idle)** | `0.21%` | `1.32%` | Sistema operando normalmente. |
| **Sob Estresse** | `132.80%` | `1.45%` | **Gargalo de Processamento Encontrado.** |

![Docker Stats Comparativo](IMG/teste_500users.png)

#### 🔍 Insights Técnicos:
1.  **Aplicação CPU-Bound:** O uso de CPU superou 100% (utilizando mais de um núcleo/thread disponível para o Docker), enquanto a memória permaneceu estável e baixa. Isso indica que o **cálculo matemático do modelo** (inferência) é a operação custosa.
2.  **Limite de Throughput:** A arquitetura atual, em um único container, suporta no máximo **15 a 18 requisições por segundo**. Acima disso, cria-se uma fila de processamento que gera latência alta.
3.  **Latência Crítica (P95):** 95% dos usuários enfrentaram tempos de resposta > 30s. Em um cenário real, isso resultaria em *timeout* e perda de receita.

---

## 🚀 Próximos Passos Sugeridos (Plano de Ação)

Como Engenheiro de ML, baseando-me nestes dados, minhas recomendações para escalar este produto seriam:

1.  **Escalabilidade Horizontal (Imediato):** Como a aplicação é *stateless*, podemos usar **Kubernetes** (HPA) para subir réplicas do container automaticamente quando a CPU passar de 70%.
2.  **Otimização do Modelo (Médio Prazo):** Converter o modelo `.pkl` para **ONNX** ou **TensorRT** para reduzir o tempo de inferência e uso de CPU.
3.  **Asincronismo:** Implementar processamento em lote (batch prediction) se o "case de uso" de negócio permitir.

---

## 💻 Como Reproduzir este Teste

Se você quiser rodar este teste na sua máquina, siga os passos:

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/SEU_USUARIO/projeto_stress_test_locust.git
    cd projeto_stress_test_locust
    ```

2.  **Prepare o Ambiente:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # ou venv\Scripts\activate no Windows
    pip install -r requirements.txt
    ```

3.  **Suba a API Alvo (Docker):**
    ```bash
    docker run -d -p 8000:8000 --name churn-app churn-api
    ```

4.  **Execute o Locust:**
    ```bash
    locust
    ```
    *Acesse http://localhost:8089 e configure para `500 usuários com Ramp up de (50 users started / second)`.*

---

## 📸 Demo em Tempo Real

![Gif de Monitoramento](/testegif.gif)

---

**Autor:** Alex Oliveira Mendes
*Conectando Data Science com Engenharia de Software.*

