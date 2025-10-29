#!/usr/bin/env python3
"""
Configuration module for Data Processing Toolkit
"""

import json
import os
from typing import Dict, Any

def load_config(config_path: str = "config.json") -> Dict[str, Any]:
    """Load configuration from JSON file."""
    default_config = {
        "processing": {
            "max_documents": 1000,
            "batch_size": 50,
            "timeout_seconds": 300
        },
        "output": {
            "format": "json",
            "compression": False,
            "include_metadata": True
        },
        "storage": {
            "enable_caching": True,
            "cache_directory": "./cache",
            "max_cache_size_mb": 100
        },
        "logging": {
            "level": "INFO",
            "file": "processing.log",
            "max_file_size_mb": 10
        }
    }
    
    if os.path.exists(config_path):
        try:
            with open(config_path, 'r') as f:
                user_config = json.load(f)
                # Merge configurations
                for section, values in user_config.items():
                    if section in default_config:
                        default_config[section].update(values)
                    else:
                        default_config[section] = values
        except Exception as e:
            print(f"Warning: Failed to load config from {config_path}: {e}")
    
    return default_config

def save_config(config: Dict[str, Any], config_path: str = "config.json"):
    """Save configuration to JSON file."""
    try:
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
        print(f"Configuration saved to {config_path}")
    except Exception as e:
        print(f"Error: Failed to save config to {config_path}: {e}")

# Example configuration
EXAMPLE_CONFIG = {
    "processing": {
        "max_documents": 500,
        "batch_size": 25,
        "timeout_seconds": 180
    },
    "output": {
        "format": "json",
        "compression": True,
        "include_metadata": True
    },
    "storage": {
        "enable_caching": True,
        "cache_directory": "./data_cache",
        "max_cache_size_mb": 200
    },
    "logging": {
        "level": "DEBUG",
        "file": "debug_processing.log",
        "max_file_size_mb": 20
    }
}