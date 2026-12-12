
import { useEffect, useState } from "react";
import {
  Area,
  AreaChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
  CartesianGrid,
} from "recharts";

import { api } from "@/lib/api";
import { DIVISION_META } from "@/lib/format";
import BrainrotImg from "@/components/BrainrotImg";
import { MutationBadge } from "@/components/LogCard";

const Counter = ({ division, value, label }) => {
  const meta = DIVISION_META[division] || {
    color: "#a0a0ab",
    label: "Unknown",
  };

  return (
    <div
      className="glass flex items-center gap-4 rounded-3xl p-6"
      data-testid={`stat-counter-${division}`}
    >
      <div
        className="grid h-14 w-14 place-items-center rounded-2xl"
        style={{ background: `${meta.color}18` }}
      >
        <span
          className="h-6 w-6 rounded-full"
          style={{
            background: meta.color,
            boxShadow: `0 0 18px ${meta.color}`,
          }}
        />
      </div>

      <div>
        <div className="font-display text-3xl font-bold text-[#C0C0C0]">
          {value}
        </div>

        <div className="label-xs">{label}</div>
      </div>
    </div>
  );
};

const RecentList = ({ title, items = [], testid }) => (
  <div className="glass rounded-3xl p-6" data-testid={testid}>
    <div className="flex items-center justify-between">
      <h3 className="font-display text-lg font-bold">{title}</h3>

      <span className="grid h-8 min-w-8 place-items-center rounded-full bg-white/5 px-2 text-sm text-zinc-400">
        {items.length}
      </span>
    </div>

    <div className="mt-4 space-y-2">
      {items.length === 0 && (
        <div className="py-8 text-center text-zinc-500">
          Nothing recorded yet
        </div>
      )}

      {items.map((l) => (
        <div
          key={l.id}
          className="flex items-center gap-3 rounded-xl p-2 transition-colors hover:bg-white/5"
        >
          <BrainrotImg
            src={l.image}
            name={l.name}
            size={40}
          />

          <div className="min-w-0 flex-1">
            <div className="truncate text-sm font-semibold">
              {l.name}
            </div>

            <MutationBadge m={l.mutation} />
          </div>

          <div className="text-sm font-semibold text-emerald-400">
            {l.value_text}
          </div>
        </div>
      ))}
    </div>
  </div>
);

export default function Statistics() {
  const [s, setS] = useState(null);

  useEffect(() => {
    let active = true;

    const load = async () => {
      try {
        const r = await api.get("/stats");

        if (active) {
          setS(r.data);
        }
      } catch (e) {
        console.error("Unable to load statistics:", e);
      }
    };

    load();

    const t = setInterval(load, 60000);

    return () => {
      active = false;
      clearInterval(t);
    };
  }, []);

  if (!s) {
    return <div className="text-zinc-500">Loading…</div>;
  }

  const counts = s.counts || {};
  const recent = s.recent || {};

  const divisions = [
    {
      id: "promax",
      label: "Promax",
    },
    {
      id: "midlight",
      label: "Midlight",
    },
    {
      id: "farmer",
      label: "Farmer",
    },
  ];

  return (
    <div className="space-y-6">
      <div className="grid gap-6 lg:grid-cols-12">
        <div
          className="glass rounded-3xl p-6 lg:col-span-7"
          data-testid="stats-chart"
        >
          <h2 className="font-display text-xl font-bold">
            Logs — Last 24 Hours
          </h2>

          <div className="mt-6 h-72">
            <ResponsiveContainer>
              <AreaChart data={s.chart || []}>
                <defs>
                  <linearGradient
                    id="g"
                    x1="0"
                    y1="0"
                    x2="0"
                    y2="1"
                  >
                    <stop
                      offset="0%"
                      stopColor="#C0C0C0"
                      stopOpacity={0.5}
                    />

                    <stop
                      offset="100%"
                      stopColor="#C0C0C0"
                      stopOpacity={0}
                    />
                  </linearGradient>
                </defs>

                <CartesianGrid
                  stroke="rgba(255,255,255,0.04)"
                  vertical={false}
                />

                <XAxis
                  dataKey="label"
                  stroke="#52525b"
                  fontSize={11}
                  tickLine={false}
                  axisLine={false}
                />

                <YAxis
                  stroke="#52525b"
                  fontSize={11}
                  tickLine={false}
                  axisLine={false}
                  allowDecimals={false}
                />

                <Tooltip
                  contentStyle={{
                    background: "#0c0c11",
                    border: "1px solid rgba(255,255,255,0.1)",
                    borderRadius: 12,
                  }}
                />

                <Area
                  type="monotone"
                  dataKey="count"
                  stroke="#C0C0C0"
                  strokeWidth={2.5}
                  fill="url(#g)"
                />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="grid gap-6 sm:grid-cols-2 lg:col-span-5">
          {divisions.map((division) => (
            <Counter
              key={division.id}
              division={division.id}
              value={counts[division.id] || 0}
              label={`${division.label} / 24 hours`}
            />
          ))}
        </div>
      </div>

      <div className="grid gap-6 lg:grid-cols-3">
        {divisions.map((division) => (
          <RecentList
            key={division.id}
            title={`Recent ${division.label} Logs`}
            items={recent[division.id] || []}
            testid={`recent-${division.id}`}
          />
        ))}
      </div>
    </div>
  );
}
