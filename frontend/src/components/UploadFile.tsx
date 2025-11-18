import React, { useState } from 'react'

export default function UploadForm() {
    const [file, setFile] = useState<File | null>(null);
    const [task, setTask] = useState<any | null>(null);
    const [status, setStatus] = useState<string | null>(null);


    async function handleUpload(e : any) {
        e.preventDefault();
        if (!file) return;


        const formData = new FormData();
        formData.append('file', file);


        const res = await fetch('http://localhost:8000/upload', {
            method: 'POST',
            body: formData
        });


        const data = await res.json();
        setTask(data);
        setStatus(data.status);
        pollStatus(data.task_id);
    }


    async function pollStatus(id : string) {
        const interval = setInterval(async () => {
            const r = await fetch(`http://localhost:8000/status/${id}`);
            const j = await r.json();
            setStatus(j.status);
            if (j.status === 'done' || j.status === 'failed') {
                clearInterval(interval);
            }
        }, 1500);
    }


    return (
        <div className="space-y-4 p-4 border rounded-lg bg-white shadow-md">
            <form onSubmit={handleUpload} className="space-y-3">
                <input
                    type="file"
                    onChange={(e: React.ChangeEvent<HTMLInputElement>) => {
                        const selected = e.target.files && e.target.files[0] ? e.target.files[0] : null;
                        setFile(selected);
                    }}
                    className="block w-full border p-2 rounded"
                />
                <button
                    type="submit"
                    className="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
                >
                    Upload
                </button>
            </form>


            {task && (
                <div className="text-sm p-2 bg-gray-100 rounded">
                    <p><strong>Task ID:</strong> {task.task_id}</p>
                    <p><strong>Status:</strong> {status}</p>
                </div>
            )}
        </div>
    );
}