import { useState } from "react";
import "./Dashboard.css";

// Sample values copied from the design. Replace with data from your backend.
const MENU = ["🏠 Dashboard", "📍 District Map", "🏛️ Infrastructure Registry", "💼 Work Monitoring",
  "📷 Weekly Field Reports", "✨ AI Progress Analysis", "✅ Review & Approvals",
  "📊 Reports & Analytics", "👥 Officers & Departments", "⚙️ Settings"];

const STATS = [
  ["🏠", "Total Habitations", "3,905", "↑2%", "#078a6a"],
  ["🛣️", "Roads Mapped", "2,442 km", "↑1%", "#1668c7"],
  ["🏛️", "Assets", "12,127", "↑3%", "#6962b5"],
  ["👷", "Ongoing Works", "128", "↑5%", "#f28a22"],
  ["⚠️", "Delayed Works", "47", "↓2%", "#de4545"],
];

const LAYERS = ["Habitations", "Roads", "Buildings", "Health Facilities", "Coverage Gaps", "Damage"];

const MANDALS = [["Paderu", 930, 760], ["Kothapalli", 1000, 700], ["Araku", 1120, 620],
  ["Chintapalli", 940, 750], ["Maredumilli", 810, 620], ["Gumma", 890, 530]];

const INSIGHTS = ["✅ 92% habitations have road connectivity", "⚠️ 460 habitations need road verification",
  "🛣️ 12 road works delayed over 30 days", "📷 243 field photos with GPS this week"];

const ACTIVITIES = [["2 mins ago", "Field report submitted from Paderu"],
  ["15 mins ago", "AI analysis: Visible Progress (Confidence: 92%)"],
  ["1 hour ago", "Work 401007EGA marked for review by AE"],
  ["2 hours ago", "New road work added in Kothapalli"]];

function Donut({ gradient, label }) {
  return <div className="donut" style={{ background: `conic-gradient(${gradient})` }}><span>{label}</span></div>;
}

export default function Dashboard() {
  const [active, setActive] = useState(MENU[0]);

  return (
    <div className="app">
      <aside className="sidebar">
        <h1>⛰️ ASR ATLAS</h1>
        <p>District Infrastructure Monitoring System</p>
        <nav>
          {MENU.map((item) => (
            <button key={item} className={item === active ? "active" : ""} onClick={() => setActive(item)}>
              {item}
            </button>
          ))}
        </nav>
      </aside>

      <main>
        <header>
          <strong>📍 ITDA PADERU | ALLURI SITHARAMA RAJU DISTRICT</strong>
          <span>📅 28 Dec – 03 Jan 2027 &nbsp; 🔔 &nbsp; TD</span>
        </header>

        <section className="banner">
          <div>Welcome to<h2>ASR ATLAS</h2>Map • Monitor • Improve</div>
          <em>Progress for a Better Tomorrow</em>
        </section>

        <section className="stats">
          {STATS.map(([icon, title, value, change, color]) => (
            <article className="card stat" key={title}>
              <i style={{ background: color }}>{icon}</i>
              <div>{title}<b>{value}</b></div>
              <small className={change[0] === "↓" ? "down" : ""}>{change}</small>
            </article>
          ))}
        </section>

        <div className="grid">
          <section className="card wide">
            <h3>📍 ASR District Atlas</h3>
            <div className="map-row">
              <div className="layers">
                <strong>Layers</strong>
                {LAYERS.map((l) => <label key={l}><input type="checkbox" defaultChecked /> {l}</label>)}
                {["Mandal", "GP", "Department"].map((f) => <select key={f}><option>{f}: All</option></select>)}
              </div>
              <iframe title="Paderu map"
                src="https://www.openstreetmap.org/export/embed.html?bbox=82.2,17.7,83.1,18.5&layer=mapnik&marker=18.08,82.66" />
            </div>
          </section>

          <section className="card">
            <h3>📊 Key Insights</h3>
            {INSIGHTS.map((t) => <p key={t}>{t}</p>)}
            <Donut gradient="#04745c 92%, #f6b13d 0" label="92%" />
            <p className="legend">🟢 Connected 🟠 Not connected</p>
          </section>

          <section className="card">
            <h3>📊 Mandal-wise Infrastructure</h3>
            <div className="bars">
              {MANDALS.map(([name, assets, road]) => (
                <div key={name}>
                  <div className="pair">
                    <span style={{ height: assets / 8 }} title={`Assets: ${assets}`} />
                    <span style={{ height: road / 8 }} title={`Road length: ${road} km`} />
                  </div>
                  <small>{name}</small>
                </div>
              ))}
            </div>
            <p className="legend">🟩 Assets 🟧 Road length (km)</p>
          </section>

          <section className="card">
            <h3>📍 Work Progress</h3>
            <Donut gradient="#04745c 68%, #f6b13d 0" label="68%" />
            <p className="legend">🟢 Completed 🟠 Remaining</p>
          </section>

          <section className="card">
            <h3>🕒 Recent Activities</h3>
            {ACTIVITIES.map(([time, text]) => <p key={time}><small>{time}</small><br />{text}</p>)}
          </section>
        </div>
      </main>
    </div>
  );
}