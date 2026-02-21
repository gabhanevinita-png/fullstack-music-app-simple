function MusicCard({ song }) {
  return (
    <div className="bg-gray-800 p-4 rounded-lg shadow-lg">
      <h3 className="font-semibold text-lg">{song.title}</h3>
      <audio controls className="w-full mt-3">
        <source src={`http://localhost:8000/${song.file_path}`} />
      </audio>
    </div>
  );
}

export default MusicCard;