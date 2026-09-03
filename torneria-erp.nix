{ config, pkgs, lib, ... }:

with lib;

let
  cfg = config.services.odoo-colegio;
in {
  # Definimos las opciones para que el módulo sea limpio y configurable
  options.services.odoo-colegio = {
    enable = mkEnableOption "Servicio de Odoo para el proyecto de Torneria bigote";
    
    user = mkOption {
      type = types.str;
      default = "userdc";
      description = "Usuario del sistema que ejecutará el servicio.";
    };

    projectDir = mkOption {
      type = types.path;
      example = "/colegio-erp/";
      description = "Ruta absoluta al directorio raíz del proyecto (donde está el flake.nix).";
    };

    port = mkOption {
      type = types.str;
      default = "8071";
      description = "Puerto en el que correrá la instancia de Odoo.";
    };
  };

  # Configuración real del servicio Systemd que se aplicará si 'enable' es true
  config = mkIf cfg.enable {
    systemd.services.odoo-colegio = {
      description = "Instancia de Odoo 18 - Colegio de Arquitectos";
      
      # Se asegura de levantar solo cuando la red y PostgreSQL estén listos
      after = [ "network.target" "postgresql.service" ]; 
      wantedBy = [ "multi-user.target" ];

      serviceConfig = {
        Type = "simple";
        User = cfg.user;
        WorkingDirectory = cfg.projectDir;
        
        # Replicamos el entorno exacto del shellHook en flake.nix
        Environment = [
          "HOME=/home/${cfg.user}" # Requerido por Nix para evaluar el flake
          "ODOO_ADDONS_PATH=${cfg.projectDir}/custom_addons"
          "ODOO_DATA_DIR=${cfg.projectDir}/.odoo_data"
          "DB_NAME=colegio_db"
          "ODOO_PORT=${cfg.port}"
          # Nos aseguramos de que el PATH del servicio tenga acceso a las herramientas básicas de Nix
          "PATH=${pkgs.nix}/bin:${pkgs.git}/bin:${pkgs.bash}/bin:/run/current-system/sw/bin"
        ];

        # Comando de arranque: Ejecuta de forma no interactiva el comando de tu flake
        ExecStart = "${pkgs.nix}/bin/nix develop .#default --command start-odoo";
        
        # Políticas de reinicio por si el servicio falla inesperadamente
        Restart = "on-failure";
        RestartSec = "5s";
      };
    };
  };
}