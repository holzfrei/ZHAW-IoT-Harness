import http from "node:http";
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import path from "node:path";

import {
  CanvasError,
  createCanvas,
  joinSession,
} from "@github/copilot-sdk/extension";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const liveServers = new Map();

const slideData = {
  title: "Vom Garagentor zur wiederholbaren KI-Methodik",
  subtitle:
    "Eine Mensch-KI-Vorgehensweise als Kern eines IoT-Prototyp-Projekts",
  problem:
    "Das bestehende Garagentor wird nur mit einer dedizierten Fernbedienung gesteuert.",
  process: [
    "Problem und Nutzen definieren",
    "Anforderungen und Grenzen festlegen",
    "Optionen recherchieren und bewerten",
    "Prototyp umsetzen",
    "Sicherheit und Nutzung evaluieren",
  ],
  roles: [
    "Berater",
    "Recherche",
    "Architektur",
    "Implementierung",
    "Prüfung",
  ],
  artifact:
    "Wiederholbare Prozessmethodik mit Rollen, Entscheidungen, Prompt-Beispielen und Prüfkriterien",
  hypothesis:
    "Ein strukturierter, dokumentierter Mensch-KI-Prozess führt zu nachvollziehbareren und sichereren Entscheidungen als ein freies KI-Gespräch.",
  evaluation:
    "Vergleich strukturierter vs. unstrukturierter Vorgehensweise: Vollständigkeit, Sicherheit, Quellenqualität, Zeitaufwand und Wiederholbarkeit.",
};

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

async function serveFile(req, res) {
  if (req.method !== "GET") {
    res.writeHead(405, { "Content-Type": "text/plain; charset=utf-8" });
    res.end("Method not allowed");
    return;
  }

  if (req.url === "/slide-data") {
    res.writeHead(200, { "Content-Type": "application/json; charset=utf-8" });
    res.end(JSON.stringify(slideData));
    return;
  }

  if (req.url !== "/" && req.url !== "/index.html") {
    res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
    res.end("Not found");
    return;
  }

  try {
    const html = await readFile(path.join(__dirname, "index.html"), "utf8");
    const rendered = html.replace(
      "{{SLIDE_DATA}}",
      escapeHtml(JSON.stringify(slideData)),
    );
    res.writeHead(200, { "Content-Type": "text/html; charset=utf-8" });
    res.end(rendered);
  } catch (error) {
    throw new CanvasError(
      "slide-assets-unavailable",
      `Die Slide-Dateien konnten nicht geladen werden: ${error.message}`,
    );
  }
}

async function openInstance(instanceId) {
  const existing = liveServers.get(instanceId);
  if (existing) return existing.url;

  const server = http.createServer((req, res) => {
    serveFile(req, res).catch((error) => {
      const status = error instanceof CanvasError ? 500 : 500;
      res.writeHead(status, { "Content-Type": "text/plain; charset=utf-8" });
      res.end(error instanceof Error ? error.message : "Unbekannter Fehler");
    });
  });

  await new Promise((resolve, reject) => {
    server.once("error", reject);
    server.listen(0, "127.0.0.1", resolve);
  });

  const address = server.address();
  if (!address || typeof address === "string") {
    server.close();
    throw new CanvasError("server-address-unavailable", "Kein HTTP-Port verfügbar.");
  }

  const url = `http://127.0.0.1:${address.port}/`;
  liveServers.set(instanceId, { server, url });
  return url;
}

createCanvas({
  id: "garage-ai-process-slide",
  description:
    "One-Pager-Slide zur Präsentation der wiederholbaren Mensch-KI-Lösungsvorgehensweise.",
  actions: [
    {
      name: "getSlideData",
      description: "Gibt die Inhalte der One-Pager-Slide zurück.",
      inputSchema: {
        type: "object",
        properties: {},
        additionalProperties: false,
      },
      handler: async () => slideData,
    },
  ],
  open: async ({ instanceId }) => {
    if (!instanceId) {
      throw new CanvasError("missing-instance-id", "instanceId ist erforderlich.");
    }
    return openInstance(instanceId);
  },
  onClose: async ({ instanceId }) => {
    const live = liveServers.get(instanceId);
    if (live) {
      await new Promise((resolve) => live.server.close(resolve));
      liveServers.delete(instanceId);
    }
  },
});

await joinSession();
