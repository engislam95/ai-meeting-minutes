import { Link } from "react-router";
import { ArrowRight, UploadCloud, Sparkles } from "lucide-react";

export default function WelcomeSection() {
  return (
    <section className="relative overflow-hidden rounded-2xl bg-gradient-to-br from-blue-600 to-indigo-700 p-6 text-white shadow-sm sm:p-8">
      <div className="relative z-10 max-w-xl">
        <div className="mb-4 flex items-center gap-2 text-sm font-medium text-blue-100">
          <Sparkles size={16} />
          Your AI Meeting Assistant
        </div>

        <h2 className="text-2xl font-bold tracking-tight sm:text-3xl">
          Turn conversations into action.
        </h2>

        <p className="mt-3 text-sm leading-6 text-blue-100 sm:text-base">
          Upload your meeting recordings and let AI generate accurate
          transcripts, summaries, decisions and action items.
        </p>

        <Link
          to="/meetings"
          className="mt-6 inline-flex items-center gap-2 rounded-lg bg-white px-5 py-3 text-sm font-semibold text-blue-700 transition hover:bg-blue-50"
        >
          <UploadCloud size={18} />
          Upload a recording
          <ArrowRight size={16} />
        </Link>
      </div>

      <div className="pointer-events-none absolute -right-12 -top-16 h-64 w-64 rounded-full bg-white/10 blur-2xl" />
    </section>
  );
}
