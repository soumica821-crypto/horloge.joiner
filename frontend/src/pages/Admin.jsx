
import BrainrotSelectionPanel from "@/components/admin/BrainrotSelectionPanel";
import { useEffect, useState, useCallback } from "react";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { api } from "@/lib/api";
import { useAuth } from "@/context/AuthContext";
import SystemPanel from "@/components/admin/SystemPanel";
import SelfBotPanel from "@/components/admin/SelfBotPanel";
import GiftCardsPanel from "@/components/admin/GiftCardsPanel";
import UsersPanel from "@/components/admin/UsersPanel";
import BlacklistPanel from "@/components/admin/BlacklistPanel";
import SlotsPanel from "@/components/admin/SlotsPanel";

const Stat = ({ label, value, testid }) => (
  <div className="glass rounded-3xl p-6" data-testid={testid}>
    <div className="label-xs">{label}</div>
    <div className="font-display mt-2 text-3xl font-bold">{value}</div>
  </div>
);

export default function Admin() {
  const [o, setO] = useState(null);
  const [clearing, setClearing] = useState(false);
  const [clearMessage, setClearMessage] = useState("");
  const [clearError, setClearError] = useState(false);

  const { refresh } = useAuth();

  const load = useCallback(() => {
    api.get("/admin/overview").then((r) => setO(r.data));
    refresh();
  }, [refresh]);

  useEffect(() => {
    load();
    const t = setInterval(load, 10000);
    return () => clearInterval(t);
  }, [load]);

  const clearLiveLogs = async () => {
    const confirmed = window.confirm(
      "Are you sure you want to clear ALL Live Logs for EVERY user? This action cannot be undone from the website."
    );

    if (!confirmed) return;

    setClearing(true);
    setClearMessage("");
    setClearError(false);

    try {
      await api.post("/admin/logs/clear");

      setClearMessage(
        "All Live Logs have been cleared successfully for everyone."
      );

      // Refresh admin overview
      load();

    } catch (error) {
      console.error("Clear Live Logs error:", error);

      setClearError(true);
      setClearMessage(
        error.response?.data?.detail || "Unable to clear Live Logs."
      );
    } finally {
      setClearing(false);
    }
  };

  if (!o) return <div className="text-zinc-500">Loading…</div>;

  return (
    <div className="space-y-8">
      <div className="fade-up">
        <div className="label-xs">Owner panel</div>
        <h1 className="font-display mt-2 text-4xl font-bold sm:text-5xl">
          Control Room<span className="text-[#C0C0C0]">.</span>
        </h1>
      </div>

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <Stat label="Users" value={o.users} testid="admin-stat-users" />
        <Stat label="Active slots" value={o.active_slots} testid="admin-stat-slots" />
        <Stat label="Logs 24h" value={o.logs_24h} testid="admin-stat-logs" />
        <Stat label="Unused gift cards" value={o.giftcards_unused} testid="admin-stat-giftcards" />
      </div>

      {/* LIVE LOGS MANAGEMENT */}
      <div className="glass rounded-3xl border border-red-500/20 p-6 sm:p-8">
        <div className="flex flex-col justify-between gap-5 sm:flex-row sm:items-center">
          <div>
            <div className="label-xs text-red-400">
              Live Logs Management
            </div>

            <h2 className="font-display mt-2 text-2xl font-bold">
              Clear Live Logs
            </h2>

            <p className="mt-2 max-w-xl text-sm text-zinc-400">
              Remove all Brainrot announcements from the website Live Logs
              for every user, including OG, Peak, High, Mid and Low.
              New announcements will continue to appear normally.
            </p>
          </div>

          <button
            type="button"
            onClick={clearLiveLogs}
            disabled={clearing}
            className="shrink-0 rounded-2xl border border-red-500/30 bg-red-500/10 px-6 py-4 font-semibold text-red-400 transition hover:border-red-500/60 hover:bg-red-500/20 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {clearing ? "CLEARING..." : "CLEAR ALL LIVE LOGS"}
          </button>
        </div>

        {clearMessage && (
          <div
            className={`mt-5 rounded-xl border p-4 text-sm ${
              clearError
                ? "border-red-500/20 bg-red-500/10 text-red-400"
                : "border-emerald-500/20 bg-emerald-500/10 text-emerald-400"
            }`}
          >
            {clearMessage}
          </div>
        )}

        <div className="mt-5 border-t border-white/5 pt-4 text-xs text-zinc-500">
          Only website Live Logs are affected. Discord messages, users,
          keys, slots and other website data remain untouched.
        </div>
      </div>

      <Tabs defaultValue="selfbot">
        <TabsList className="h-auto flex-wrap gap-1 rounded-2xl border border-white/5 bg-white/[0.03] p-1.5">
          {[
            ["selfbot", "Self Bot"],
            ["system", "System & Bots"],
            ["gift", "Gift Cards"],
            ["users", "Users & Whitelist"],
            ["blacklist", "Brainrot Blacklist"],
            ["slots", "Slots"],
            ["brainrots", "Brainrot Selection"],
          ].map(([v, l]) => (
            <TabsTrigger
              key={v}
              value={v}
              data-testid={`admin-tab-${v}`}
              className="rounded-xl px-4 py-2.5 data-[state=active]:bg-white/10 data-[state=active]:text-white"
            >
              {l}
            </TabsTrigger>
          ))}
        </TabsList>

        <TabsContent value="selfbot" className="mt-6">
          <SelfBotPanel o={o} reload={load} />
        </TabsContent>

        <TabsContent value="system" className="mt-6">
          <SystemPanel o={o} reload={load} />
        </TabsContent>

        <TabsContent value="gift" className="mt-6">
          <GiftCardsPanel reload={load} />
        </TabsContent>

        <TabsContent value="users" className="mt-6">
          <UsersPanel />
        </TabsContent>

        <TabsContent value="blacklist" className="mt-6">
          <BlacklistPanel o={o} reload={load} />
        </TabsContent>

        <TabsContent value="slots" className="mt-6">
          <SlotsPanel />
        </TabsContent>

        <TabsContent value="brainrots" className="mt-6">
          <BrainrotSelectionPanel o={o} reload={load} />
        </TabsContent>
      </Tabs>
    </div>
  );
}
