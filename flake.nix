{
  description = "Entorno de desarrollo Odoo 18 y Microservicios para Torneria";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-24.11";
  };

  outputs = { self, nixpkgs }:

  let
    system = "x86_64-linux";
    pkgs = import nixpkgs { inherit system; config.allowUnfree = true; };

    mkOdooScript = name: path: pkgs.writeShellScriptBin name (builtins.readFile path);

    # Creamos un paquete para cada comando
    odooStart = mkOdooScript "start-odoo" ./apps/odoo/bin/start-odoo.sh;
    odooInit  = mkOdooScript "init-odoo"  ./apps/odoo/bin/init-odoo.sh;
    odooClean = mkOdooScript "clean-odoo" ./apps/odoo/bin/clean-odoo.sh;
    odooDesktop = mkOdooScript "crear-desktop-file" ./apps/odoo/bin/crear_desktop_file.sh;
    runTool     = mkOdooScript "run-tool"             ./apps/odoo/bin/run-tool.sh;

  in {
    devShells.${system} = {
      
      # 1. Entorno Raíz / Infraestructura Global (ERP)
      default = pkgs.mkShell {
        nativeBuildInputs = with pkgs; [
          odoo
          postgresql
          python3
          firefox
          netcat # chequeo de disponibilidad de puerto 8069(o el que use odoo) para ejecutar firefox
          cloudflared

          #Scripts como paquetes/derivaciones de sistema
          odooStart
          odooInit
          odooClean
          odooDesktop
          runTool
        ];

        shellHook = ''
          echo "--- Entorno ERP Torneria Activado ---"
          export ODOO_ADDONS_PATH="$(pwd)/apps/odoo/custom_addons"
          export ODOO_DATA_DIR="$(pwd)/apps/odoo/.odoo_data"
          export DB_NAME="torneria_db"
          export ODOO_PORT="8074"
          
          export SMTP_HOST="127.0.0.1"
          export SMTP_PORT="1025"

          crear-desktop-file # Ejecucion del bash que crea el acceso directo y le da permisos de ejecucion
          
          echo "Comandos disponibles: start-odoo, init-odoo, clean-odo, run-tool [nombre tool]"
        '';
      };

      # 2. Entorno Aislado para el microservicio (FastAPI/uv)
      filtro-de-leads = pkgs.mkShell {
        nativeBuildInputs = with pkgs; [
          python3
          uv
        ];

        env = {
          ODOO_URL = "http://127.0.0.1:8074";
          ODOO_DB = "torneria_db";
          ODOO_USER = "admin";
        };

        shellHook = ''
          echo "--- Entorno Microservicio: filtro-de-leads Activado ---"
          echo "Python $(python3 --version) | uv $(uv --version)"
          
          if [ ! -d ".venv" ]; then
            echo "Aviso: No se detectó un entorno virtual."
            echo "Inicializá el proyecto ejecutando:"
            echo "  uv init --app ."
            echo "  uv add fastapi uvicorn pydantic httpx"
          else
            echo "Entorno virtual detectado."
            echo "Para levantar el servidor ejecutá: uv run uvicorn main:app --reload --port 8080"
          fi
        '';
      };

      # Entorno Aislado para el bot de WhatsApp (FastAPI/uv)
      wapp-bot = pkgs.mkShell {
        nativeBuildInputs = with pkgs; [
          python3
          uv
        ];

        # Variables base
        env = {
          PORT = "8081";
          VERIFY_TOKEN = "token_de_torneria_seguro"; # Para validar el webhook de Meta
          PHONE_NUMBER_ID=1412854611903772;
          WHATSAPP_TOKEN="EAAXAIF911BABSsvImhmZCf6Ojri9yynNbBZA6ygq61AzqVuvyfrcClHnjZC3cYUwIpezie3pWvPrekdsaUmOL3ebAHTTHk5EDeAkGJcRXHE9olByKmWytt3GqvWZCO6vWhbxMPZCg7HL708nhU6VZAUncqqbEDq2SEiqVvHy7RNqVBBOl4jA6ENZAUOAZBibrsX8kwZDZD";
          WHATSAPP_API_URL = "https://graph.facebook.com/v19.0/";
        };

        shellHook = ''
          echo "--- Entorno Microservicio: wapp-bot Activado ---"
          echo "Python $(python3 --version) | uv $(uv --version)"
          
          if [ ! -d "apps/wapp-bot/.venv" ]; then
            echo "Aviso: No se detectó un entorno virtual en wapp-bot."
            echo "Navegá a apps/wapp-bot e inicializá el proyecto:"
            echo "  uv init --app ."
            echo "  uv add fastapi uvicorn pydantic httpx pydantic-settings"
          else
            echo "Entorno virtual detectado."
            echo "Para levantar el servidor ejecutá: uv run uvicorn app.main:app --reload --port \$PORT"
          fi
        '';
      };
    };
  };

}