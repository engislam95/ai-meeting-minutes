import { useRef, useState } from "react";
import { useNavigate } from "react-router";
import { UploadCloud, FileAudio, X, LoaderCircle } from "lucide-react";

import { useUploadMeetingMutation } from "../../api/meetingsApi";

import type { FetchBaseQueryError } from "@reduxjs/toolkit/query";

function getUploadErrorMessage(error: unknown): string {
  if (!error || typeof error !== "object") {
    return "Something went wrong. Please try again.";
  }

  if ("status" in error) {
    const apiError = error as FetchBaseQueryError;

    if ("data" in apiError && apiError.data) {
      if (typeof apiError.data === "string") {
        return apiError.data;
      }

      if (typeof apiError.data === "object" && "detail" in apiError.data) {
        return String(apiError.data.detail);
      }
    }

    return `Upload failed (${apiError.status}).`;
  }

  return "Something went wrong. Please try again.";
}

const MAX_FILE_SIZE = 100 * 1024 * 1024; // 100 MB

export default function AudioUploader() {
  const inputRef = useRef<HTMLInputElement>(null);
  const navigate = useNavigate();

  const [file, setFile] = useState<File | null>(null);
  const [isDragging, setIsDragging] = useState(false);

  const [uploadMeeting, { isLoading, error }] = useUploadMeetingMutation();

  const selectFile = (selectedFile?: File) => {
    if (!selectedFile || isLoading) return;

    if (!selectedFile.type.startsWith("audio/")) {
      alert("Please select a valid audio file.");
      return;
    }

    if (selectedFile.size > MAX_FILE_SIZE) {
      alert("File size must not exceed 100 MB.");
      return;
    }

    setFile(selectedFile);
  };

  const handleUpload = async () => {
    if (!file) return;

    try {
      const result = await uploadMeeting(file).unwrap();

      navigate(`/meetings/${result.id}`);
    } catch (err) {
      console.error("Upload failed:", err);
    }
  };

  return (
    <div className="space-y-5">
      <div
        onDragOver={(event) => {
          event.preventDefault();
          setIsDragging(true);
        }}
        onDragLeave={() => setIsDragging(false)}
        onDrop={(event) => {
          event.preventDefault();
          setIsDragging(false);

          if (!isLoading) {
            selectFile(event.dataTransfer.files[0]);
          }
        }}
        onClick={() => {
          if (!isLoading) inputRef.current?.click();
        }}
        className={`
          flex cursor-pointer flex-col items-center justify-center
          rounded-2xl border-2 border-dashed p-8 text-center
          transition-colors sm:p-12
          ${
            isDragging
              ? "border-blue-500 bg-blue-50"
              : "border-slate-300 bg-white hover:border-blue-400 hover:bg-slate-50"
          }
        `}
      >
        <div className="rounded-full bg-blue-50 p-4">
          <UploadCloud size={32} className="text-blue-600" />
        </div>

        <h3 className="mt-5 text-lg font-semibold text-slate-900">
          Drop your audio file here
        </h3>

        <p className="mt-2 text-sm text-slate-500">
          Or click to browse your computer
        </p>

        <span className="mt-4 text-xs text-slate-400">
          Audio recordings only
        </span>

        <input
          ref={inputRef}
          type="file"
          accept="audio/*"
          disabled={isLoading}
          className="hidden"
          onChange={(event) => {
            selectFile(event.target.files?.[0]);
            event.target.value = "";
          }}
        />
      </div>

      {file && (
        <div className="flex items-center justify-between rounded-xl border border-slate-200 bg-white p-4">
          <div className="flex min-w-0 items-center gap-3">
            <div className="rounded-lg bg-blue-50 p-3">
              <FileAudio className="text-blue-600" />
            </div>

            <div className="min-w-0">
              <p className="truncate text-sm font-medium text-slate-900">
                {file.name}
              </p>

              <p className="text-xs text-slate-500">
                {(file.size / (1024 * 1024)).toFixed(2)} MB
              </p>
            </div>
          </div>

          <button
            type="button"
            disabled={isLoading}
            onClick={() => setFile(null)}
            className="rounded-lg p-2 text-slate-400 hover:bg-slate-100"
            aria-label="Remove selected file"
          >
            <X size={18} />
          </button>
        </div>
      )}

      {error && (
        <p role="alert" className="text-sm text-red-600">
          {getUploadErrorMessage(error)}
        </p>
      )}

      <button
        type="button"
        disabled={!file || isLoading}
        onClick={handleUpload}
        className="flex w-full items-center justify-center gap-2 rounded-lg bg-blue-600 px-5 py-3 font-medium text-white transition hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-50"
      >
        {isLoading ? (
          <>
            <LoaderCircle size={18} className="animate-spin" />
            Uploading...
          </>
        ) : (
          <>
            <UploadCloud size={18} />
            Upload recording
          </>
        )}
      </button>
    </div>
  );
}
