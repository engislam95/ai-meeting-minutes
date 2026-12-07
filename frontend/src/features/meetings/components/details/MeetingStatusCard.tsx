import { LoaderCircle, CheckCircle2, XCircle, FileAudio } from "lucide-react";

import type {
  MeetingStatusResponse,
  MeetingStatus,
} from "../../types/meeting.types";

interface MeetingStatusCardProps {
  meeting: MeetingStatusResponse;
}

const statusConfig = {
  uploaded: {
    label: "Uploaded",
    description: "Your recording has been uploaded successfully.",
    icon: FileAudio,
    color: "text-blue-600",
    background: "bg-blue-50",
  },
  transcribing: {
    label: "Transcribing",
    description: "Whisper is processing your audio recording.",
    icon: LoaderCircle,
    color: "text-amber-600",
    background: "bg-amber-50",
  },
  transcribed: {
    label: "Transcribed",
    description: "Your transcript is ready.",
    icon: CheckCircle2,
    color: "text-green-600",
    background: "bg-green-50",
  },
  failed: {
    label: "Failed",
    description: "Something went wrong while processing your recording.",
    icon: XCircle,
    color: "text-red-600",
    background: "bg-red-50",
  },
} satisfies Record<
  MeetingStatus,
  {
    label: string;
    description: string;
    icon: typeof FileAudio;
    color: string;
    background: string;
  }
>;

export default function MeetingStatusCard({ meeting }: MeetingStatusCardProps) {
  const currentStatus = statusConfig[meeting.status];
  const StatusIcon = currentStatus.icon;

  const isProcessing =
    meeting.status === "uploaded" || meeting.status === "transcribing";

  return (
    <section className="rounded-2xl border border-slate-200 bg-white p-6">
      <div className="flex items-center gap-4">
        <div className="rounded-xl bg-blue-50 p-3">
          <FileAudio className="text-blue-600" size={28} />
        </div>

        <div className="min-w-0">
          <h2 className="truncate font-semibold text-slate-900">
            {meeting.filename}
          </h2>

          <p className="mt-1 text-sm text-slate-500">
            Meeting ID: {meeting.id}
          </p>
        </div>
      </div>

      <div className="my-6 border-t border-slate-100" />

      <div className="flex items-center gap-3">
        <div className={`rounded-xl p-3 ${currentStatus.background}`}>
          <StatusIcon
            size={24}
            className={`${currentStatus.color} ${
              meeting.status === "transcribing" ? "animate-spin" : ""
            }`}
          />
        </div>

        <div>
          <p className="font-semibold text-slate-900">{currentStatus.label}</p>

          <p className="text-sm text-slate-500">{currentStatus.description}</p>
        </div>
      </div>

      {isProcessing && (
        <div className="mt-6">
          <div className="h-2 overflow-hidden rounded-full bg-slate-100">
            <div className="h-full w-1/2 animate-pulse rounded-full bg-blue-600" />
          </div>

          <p className="mt-2 text-xs text-slate-400">
            Checking processing status automatically...
          </p>
        </div>
      )}

      <div className="mt-6 border-t border-slate-100 pt-4">
        <p className="text-xs text-slate-400">
          Uploaded:{" "}
          {meeting.created_at && !isNaN(Date.parse(meeting.created_at))
            ? new Date(meeting.created_at).toLocaleString()
            : "Date unavailable"}
        </p>
      </div>
    </section>
  );
}
