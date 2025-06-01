// components/ui/generatable.tsx
import React, { useRef, useEffect, CSSProperties } from "react";

interface User {
    identifier: any;
}

interface WidgetEmbedProps {
    locale: string;
    src: string; // backend endpoint where we POST the full HTML
    user?: User | null;
    theme?: "light" | "dark" | null;
    experimentFlags?: Record<string, any>;
    width?: string | number;
    height?: string | number;
    style?: CSSProperties;
}

const WidgetEmbed: React.FC<WidgetEmbedProps> = ({
    locale,
    src,
    user = null,
    theme = null,
    experimentFlags = {},
    width = "100%",
    height = "500px",
    style = {},
}) => {
    const iframeRef = useRef<HTMLIFrameElement>(null);

    // A tiny CSS-spinner HTML to show while waiting for the backend:
    const spinnerHTML = `
    <html>
      <head>
        <style>
          body {
            margin: 0;
            background: transparent;
            display: flex;
            align-items: center;
            justify-content: center;
            height: 100vh;
          }
          .spinner {
            width: 48px;
            height: 48px;
            border: 5px solid rgba(255, 255, 255, 0.2);
            border-top-color: white;
            border-radius: 50%;
            animation: spin 1s ease-in-out infinite;
          }
          @keyframes spin {
            to { transform: rotate(360deg); }
          }
        </style>
      </head>
      <body>
        <div class="spinner"></div>
      </body>
    </html>
  `;

    // Whenever the widget mounts (or src/locale/user/etc change), re‐POST the entire parent page
    useEffect(() => {
        // 1) Show spinner:
        if (iframeRef.current) {
            iframeRef.current.srcdoc = spinnerHTML;
        }

        // 2) Grab the full parent‐page HTML:
        const fullPageHTML = document.documentElement.outerHTML;

        // 3) POST it to the backend:
        fetch(src, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                Accept: "text/html",
            },
            body: JSON.stringify({
                html_page: fullPageHTML,
                instructions: "",
                context: "",
            }),
        })
            .then((res) => {
                if (!res.ok) {
                    throw new Error(`Server responded with ${res.status}`);
                }
                return res.text();
            })
            .then((returnedHTML) => {
                // 4) Once the server replies with plain HTML, replace the iframe's contents:
                if (iframeRef.current) {
                    iframeRef.current.srcdoc = returnedHTML;
                }
            })
            .catch((err) => {
                console.error("Error fetching widget content:", err);
                // Optionally show an error inside the iframe
                if (iframeRef.current) {
                    iframeRef.current.srcdoc = `
            <html><body style="color: red; padding: 1em;">
              <h3>Failed to load widget</h3>
              <pre>${err.message}</pre>
            </body></html>
          `;
                }
            });
    }, [
        src,
        locale,
        user,
        theme,
        // If you want to re‐post whenever the flags or user change, include them in deps:
        JSON.stringify(experimentFlags),
    ]);

    return (
        <iframe
            ref={iframeRef}
            // We no longer use `src=`: everything is done via srcdoc
            width={width}
            height={height}
            style={{ border: 0, overflow: "hidden", ...style }}
            title="Generatable Widget"
            // allowTransparency if you want transparent backgrounds, etc.
        />
    );
};

export default WidgetEmbed;
