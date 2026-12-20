import { useState } from "react";
import { useAuth } from "./auth";
import { IssueList } from "./components/IssueList";
import { IssueDetail } from "./components/IssueDetail";
import { Issue } from "./api/client";

function App() {
  const { user, loading, login, logout } = useAuth();
  const [selectedIssue, setSelectedIssue] = useState<any | null>(null);

  // If loading, show skeleton; otherwise render
  if (loading) {
    return (
      <div className="app">
        <header>
          <h1>lumen-forge-ryan-vo</h1>
          <span>AI/ML Developer Tools — Loading auth...</span>
        </header>
        <main className="main-layout">
          <p>Initializing authentication...</p>
        </main>
      </div>
    );
  }

  return (
    <div className="app">
      <header>
        <h1>lumen-forge-ryan-vo</h1>
        <span>AI/ML Developer Tools — Rust Issue Tracker</span>
        {user ? (
          <>
            <span className="user-info">
              Welcome, {user.name || user.email || user.sub}
              <button
                onClick={logout}
                style={{ marginLeft: "12px", background: "none", border: "none", color: "#667080", cursor: "pointer", fontSize: "12px" }}
              >
                Logout
              </button>
            </span>
          </>
        ) : (
          <div>
            <button
              onClick={() => {
                // Initiate PKCE login - redirect to Keycloak
                const state = btoa(JSON.stringify({
                  url: window.location.pathname,
                  method: "POST",
                  body: JSON.stringify({ redirect_uri: window.location.origin + "/api/v1/auth/callback" })
                }));
                const loginUrl = `/api/v1/auth/login?state=${state}`;
                window.location.href = loginUrl;
              }}
              style={{ marginRight: "8px", padding: "6px 12px", background: "#3b82f6", color: "white", border: "none", borderRadius: "4px", cursor: "pointer" }}
            >
              Login
            </button>
          </div>
        )}
      </header>
      <main className="main-layout">
        <aside className="sidebar">
          <IssueList onIssueSelect={setSelectedIssue} />
        </aside>
        <section className="content">
          <IssueDetail issue={selectedIssue} />
        </section>
      </main>
      <footer>
        lumen-forge-ryan-vo &copy; 2025 Ryan Vo{" "}
        <span>{"ryandtvo@gmail.com"}</span>
      </footer>
    </div>
  );
}

export default App;
