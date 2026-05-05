@rem ---------------------------------------------------------------
@rem Load variables file
@rem ---------------------------------------------------------------
@cd %~dp0
@call ../configuration/variables.bat

@rem ---------------------------------------------------------------
@rem Execute
@rem ---------------------------------------------------------------
@call %activate_anaconda%
@%python% python/readm_pipeline.py

@echo.
@pause