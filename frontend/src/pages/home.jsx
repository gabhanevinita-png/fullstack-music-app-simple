import { useEffect, useState } from "react";
import MusicCard from "../components/MusicCard";

function Home() {
  const [songs, setSongs] = useState([]);

  useEffect(() => {
    fetch("http://localhost:8000/songs")
      .then(res => res.json())
      .then(data => setSongs(data));
  }, []);

  return (
    <div className="p-8 grid grid-cols-3 gap-6">
      {songs.map(song => (
        <MusicCard key={song.id} song={song} />
      ))}
    </div>
  );
}

export default Home;