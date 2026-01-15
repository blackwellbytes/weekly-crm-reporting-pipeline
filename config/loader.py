"""
Helper module for loading pipeline configuration.
"""

import yaml

def load_pipeline_config():
    """
    Load the pipeline configuration from 'config/pipeline.yaml'.
    
    Returns:
        dict: Parsed YAML configuration.
    """
    
    with open("config/pipeline.yaml", "r") as f:
        return yaml.safe_load(f)
