from flask import Flask, config


def create_app():
    
    app= Flask(__name__,instance_relative_config=True)
    app.config.from_pyfile('config.py',silent=True)
    # app.config.from_object(config.DevelopmentConfig)
    
    
    
    
    return app


app = create_app()

from pkg import routes