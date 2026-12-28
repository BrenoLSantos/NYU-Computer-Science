def format_time(seconds):
    """Formats a length of time as minutes and seconds.

    This function is finished: call it, don't change it.

    Args:
        seconds (int): A length of time in seconds.

    Returns:
        str: The time as minutes:seconds, with the seconds always two digits,
            such as "4:05".
    """
    return f"{seconds // 60}:{seconds % 60:02d}"

class Song:
    def __init__(self, title, artist, seconds):
        """Creates a song.

        Args:
            title (str): The song's title.
            artist (str): The song's artist.
            seconds (int): The song's length in seconds.
        """
        # Step 1: write this method
        self.title = title
        self.artist = artist
        self.seconds = int(seconds)

    def get_length(self):
        """Gives the song's length in minutes and seconds.

        Returns:
            str: The length as minutes:seconds, such as "4:05".
        """
        # Step 1: write this method
        return f"{format_time(self.seconds)}"

class Playlist:
    def __init__(self, name):
        """Creates a playlist with no songs in it yet.

        Args:
            name (str): The playlist's name.
        """
        self.name = name
        self.songs = []
        # Step 2: write this method   

    def add_song(self, song):
        """Adds a song to the end of the playlist.

        Args:
            song (Song): The song to add.
        """
        # Step 2: write this method
        self.songs.append(song)

    def get_total_time(self):
        """Adds up the length of every song in the playlist.

        Returns:
            str: The total as minutes:seconds, or "0:00" for an empty playlist.
        """
        # Step 3: write this method
        total_seconds = []
        for item in self.songs:
            total_seconds.append(int(item.seconds))
        return f"{format_time(sum(total_seconds))}"

    def get_longest_song(self):
        """Finds the song with the most seconds. On a tie, the one added first
        wins.

        Returns:
            Song: The longest song, or None if the playlist is empty.
        """
        # Step 4: write this method
        if len(self.songs) == 0:
            return None
        longest = self.songs[0]
        for song in self.songs:
            if song.seconds > longest.seconds:
                longest = song
        return longest

    def show(self):
        """Prints the playlist's name, song count and total time, then one
        numbered line per song."""
        # Step 5: write this method
        print(f"{self.name} ({len(self.songs)} songs, {self.get_total_time()})")
        accumulator = 1
        for song in self.songs:
            print(f"{accumulator}. {song.title} - {song.artist} ({song.get_length()})")
            accumulator += 1


if __name__ == "__main__":
    # Step 1: one song
    song = Song("Empire State of Mind", "Jay-Z", 276)
    print(song.title, song.get_length())        # Empire State of Mind 4:36

    # Step 2: a playlist that holds Song objects
    road_trip = Playlist("Road Trip")
    road_trip.add_song(song)
    road_trip.add_song(Song("New York, New York", "Frank Sinatra", 206))
    road_trip.add_song(Song("Welcome to New York", "Taylor Swift", 212))
    print(road_trip.name, len(road_trip.songs))  # Road Trip 3

    # Step 3: the total time
    print(road_trip.get_total_time())            # 11:34

    # Step 4: the longest song is a Song object, so print its title
    print(road_trip.get_longest_song().title)    # Empire State of Mind

    # Step 5: the whole playlist
    road_trip.show()
