import { ArrowLeft, Mic2 } from "lucide-react";
import { Link } from "react-router";

import AudioUploader from "../components/upload/AudioUploader";

export default function MeetingsPage() {
  return (
    <div className="mx-auto max-w-4xl space-y-8">
      <div>
        <Link
          to="/"
          className="mb-5 inline-flex items-center gap-2 text-sm text-slate-500 hover:text-slate-900"
        >
          <ArrowLeft size={16} />
          Back to Dashboard
        </Link>

        <div className="flex items-center gap-3">
          <div className="rounded-xl bg-blue-50 p-3">
            <Mic2 size={24} className="text-blue-600" />
          </div>

          <div>
            <h2 className="text-2xl font-bold text-slate-900">
              Upload a Meeting
            </h2>

            <p className="mt-1 text-sm text-slate-500">
              Upload your recording to generate a transcript and AI-powered
              meeting minutes.
            </p>
          </div>
        </div>
      </div>

      <section className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm sm:p-8">
        <AudioUploader />
      </section>
    </div>
  );
}
