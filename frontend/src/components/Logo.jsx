
import { Link } from "react-router-dom";

export const ClockMark = ({ size = 38 }) => (
  <svg
    width={size}
    height={size}
    viewBox="0 0 40 40"
    fill="none"
    xmlns="http://www.w3.org/2000/svg"
    aria-hidden
  >
    <defs>
      <linearGradient id="silver-ring" x1="5" y1="4" x2="35" y2="36">
        <stop offset="0%" stopColor="#FFFFFF" />
        <stop offset="35%" stopColor="#AEB4BE" />
        <stop offset="65%" stopColor="#F4F5F7" />
        <stop offset="100%" stopColor="#666D78" />
      </linearGradient>

      <linearGradient id="silver-hands" x1="12" y1="10" x2="29" y2="29">
        <stop offset="0%" stopColor="#FFFFFF" />
        <stop offset="100%" stopColor="#AEB4BE" />
      </linearGradient>
    </defs>

    <circle
      cx="20"
      cy="20"
      r="17"
      stroke="url(#silver-ring)"
      strokeWidth="2.4"
    />

    <circle
      cx="20"
      cy="20"
      r="14"
      stroke="#FFFFFF"
      strokeOpacity="0.12"
      strokeWidth="0.7"
    />

    {[...Array(12)].map((_, i) => (
      <line
        key={i}
        x1="20"
        y1="5.5"
        x2="20"
        y2={i % 3 === 0 ? 9 : 7.5}
        stroke="#E8EAED"
        strokeWidth={i % 3 === 0 ? "1.8" : "1.2"}
        strokeLinecap="round"
        transform={`rotate(${i * 30} 20 20)`}
      />
    ))}

    <line
      x1="20"
      y1="20"
      x2="20"
      y2="10.5"
      stroke="url(#silver-hands)"
      strokeWidth="2.5"
      strokeLinecap="round"
    />

    <line
      x1="20"
      y1="20"
      x2="27"
      y2="24"
      stroke="#D8DCE2"
      strokeWidth="2.5"
      strokeLinecap="round"
    />

    <circle cx="20" cy="20" r="2.5" fill="#FFFFFF" />
  </svg>
);

export const Logo = () => (
  <Link
    to="/"
    className="flex items-center gap-2.5 shrink-0"
    data-testid="logo-link"
  >
    <ClockMark />

    <span className="font-display text-lg font-bold leading-none bg-gradient-to-b from-white via-[#C9CDD4] to-[#777F8B] bg-clip-text text-transparent">
      Horloge
    </span>

    <span className="rounded-full border border-white/15 bg-white/[0.06] px-2.5 py-1 text-xs font-semibold text-[#D8DCE2]">
      Joiner
    </span>
  </Link>
);
