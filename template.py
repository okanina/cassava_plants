import os
from pathlib import Path

list_of_files = [
    "src/__init__.py",
    "src/components/__init__.py",
    "src/components/data_ingestion.py",
    "src/components/data_transformation.py",
    "src/components/data_loader.py",
    "src/components/model_trainer.py",
    "src/components/model_evaluation.py",
    "src/pipeline/__init__.py",
    "src/pipeline/training_pipepline.py",
    "src/pipeline/prediction_pipeline.py",
    "src/config/__init__.py",
    "src/config/configuration.py",  
    "src/entity/__init__.py",
    "src/entity/config_entity.py",
    "src/entity/artifact_entity.py",
    "src/utils/__init__.py",
    "src/utils/common.py",
    "src/logger.py",
    "src/exception.py",
    "src/constant/__init__.py",
    "setup.py",
    "requirements.txt",
    "param.yaml",
    "dvc.yaml"
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir !="":
        os.makedirs(filedir, exist_ok=True)

    if (not os.path.exists(filepath)) or (os.path.getsize(filepath)==0):
        with open(filepath, "w") as f:
            pass
