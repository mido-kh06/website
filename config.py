"""
Configuration Flask pour Santé 5G.
Charge les variables d'environnement depuis .env
"""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Configuration de base."""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'fallback-secret-key')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', 'fallback-jwt-secret')
    JWT_ACCESS_TOKEN_EXPIRES = int(os.environ.get('JWT_ACCESS_TOKEN_EXPIRES', 3600))
    ANONYMIZATION_HMAC_KEY = os.environ.get('ANONYMIZATION_HMAC_KEY', 'fallback-hmac-key')
    ENCRYPTION_KEY = os.environ.get('ENCRYPTION_KEY', 'fallback-encryption-key-32b!!')


class DevelopmentConfig(Config):
    """Configuration développement."""
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL', 'sqlite:///sante_5g_dev.db'
    )


class TestingConfig(Config):
    """Configuration tests."""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///sante_5g_test.db'
    JWT_ACCESS_TOKEN_EXPIRES = 300


class ProductionConfig(Config):
    """Configuration production."""
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')


config_by_name = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
