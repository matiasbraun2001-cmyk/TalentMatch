import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { App } from "./App";
import { leerArchivo } from "./lector";
import { CONFIG, crearServidor } from "./servidor";
import "./estilos.css";

createRoot(document.getElementById("root")!).render(<StrictMode><App servidor={CONFIG ? crearServidor(CONFIG, leerArchivo) : null} /></StrictMode>);
