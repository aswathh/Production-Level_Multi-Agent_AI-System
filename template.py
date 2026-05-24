import os
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO,format='[%(asctime)s]:%(message)s')

list_of_files = [
    #src
    "src/__init__.py",
    "src/api/__init__.py",
    "src/api/app.py",
    "src/api/routes/__init__.py",
    "src/api/routes/health.py",
    "src/api/routes/query.py",
    "src/api/routes/session.py",
    "src/api/routes/feedback.py",
    "src/api/schemas/__init__.py",
    "src/api/schemas/request.py",
    "src/api/schemas/response.py",
    "src/api/middleware/__init__.py",
    "src/api/middleware/logging_midddleware.py",
    "src/api/middleware/auth_middleware.py",
    "src/api/middleware/rate_limit_middleware.py",
    "src/agents/__init__.py",
    "src/agents/supervisor.py",
    "src/agents/researcher.py",
    "src/agents/analyst.py",
    "src/agents/writer.py",
    "src/agents/critic.py",
    "src/graph/__init__.py",
    "src/graph/state.py",
    "src/graph/graph.py",
    "src/graph/runner.py",
    "src/mcp/__init__.py",
    "src/mcp/config.py",
    "src/mcp/client.py",
    "src/memory/__init__.py",
    "src/memory/redis_memory.py",
    "src/memory/chroma_memory.py",
    "src/memory/manager.py",
    "src/core/__init__.py"
    "src/core/config.py",
    "src/core/logging.py",
    "src/core/exceptions.py",
    #pipeline stages
    "pipelines/stage_01_data_ingestion.py",
    "pipelines/stage_02_preprocessing.py",
    "pipelines/stage_03_embeddings.py",
    "pipelines/stage_04_evaluation.py",
    #tests
    "tests/unit/test_graph.py",
    "tests/unit/test_agent.py",
    "tests/unit/test_memory.py",
    "tests/unit/test_mcp.py",
    "tests/integration/test_api.py",
    #docker
    "docker/Dockerfile",
    "docker/.dockerignore",
    "docker-compose.yml",
    #kbs
    "k8s/base/namespace.yaml",
    "k8s/base/configmap.yaml",
    "k8s/base/secret.yaml",
    "k8s/base/deployment.yaml",
    "k8s/base/service.yaml",
    "k8s/base/ingress.yaml",
    "k8s/base/hpa.yaml",
    "k8s/overlays/staging/kustomization.yaml",
    "k8s/overlays/production/kustomization.yaml",
    #github actions
    ".github/worflows/ci.yaml",
    ".github/worflows/cd.yaml",
    #dependencies
    "requirements.txt"

]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename=os.path.split(filepath)

    if filedir !="":
        os.makedirs(filedir,exist_ok=True)
        logging.info(f"creating a file dir :{filedir} for a file :{filename}")
    
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath)==0):
        with open(filepath,"w") as f:
            pass
            logging.info(f"creating an empty file:{filepath}")

    else:
        logging.info(f"{filename} is already exists")