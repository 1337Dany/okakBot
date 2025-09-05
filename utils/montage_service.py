from moviepy import VideoFileClip, CompositeVideoClip, TextClip, ImageSequenceClip
import numpy as np
from io import BytesIO
from utils.text_formatter import text_formatter


def remove_green_screen(frame, threshold=0.7, smoothness=20):
    """
    Remove green screen from a frame using chroma key technique
    """
    frame = frame.astype(float) / 255.0
    r, g, b = frame[:, :, 0], frame[:, :, 1], frame[:, :, 2]
    green_ratio = g / (r + b + 1e-6)
    mask = np.where(green_ratio > threshold, 1, 0)
    mask = np.clip(mask * smoothness, 0, 1)

    rgba_frame = np.zeros((frame.shape[0], frame.shape[1], 4))
    rgba_frame[:, :, :3] = frame
    rgba_frame[:, :, 3] = 1 - mask

    return (rgba_frame * 255).astype(np.uint8)


class okakEditor():

    def __init__(self):
        try:
            # Load and trim video
            video = VideoFileClip('./resources/videos/Explosion.mp4')
            trimmed_video = video.subclipped(0, 2)

            # Process frames for green screen removal
            processed_frames = []
            for frame in trimmed_video.iter_frames():
                processed_frame = remove_green_screen(frame, 0.65)
                processed_frames.append(processed_frame)

            self.processed_clip = ImageSequenceClip(processed_frames, fps=trimmed_video.fps)

            # Clean up
            video.close()
            trimmed_video.close()

        except Exception as e:
            print(f"Error creating GIF: {e}")
            raise

    async def create_gif_in_memory(self, **kwargs):
        """
        Create GIF in memory without saving to file

        Returns:
            BytesIO object containing the GIF data
        """
        # Default parameters
        params = {
            'text': "Your Text Here",
            'text_position': "center",
            'text_color': "white",
            'text_size': 120,
            'fps': 10,
        }
        params.update(kwargs)

        try:

            # Create text clip
            text_clip = TextClip(
                font='./resources/fonts/ARIAL.ttf',
                text=text_formatter.align_text(params['text']) + '\n',
                font_size=params['text_size'],
                color=params['text_color'],
                bg_color=(0, 0, 0, 0)
            ).with_duration(self.processed_clip.duration)

            if params['text_position'] in ["top", "bottom", "center"]:
                text_clip = text_clip.with_position(params['text_position'])
            else:
                text_clip = text_clip.with_position(params['text_position'])

            # Create composite
            final_clip = CompositeVideoClip([
                self.processed_clip,
                text_clip
            ], size=(self.processed_clip.w, self.processed_clip.h))

            temp_webm_path = './resources/temp/output.webm'
            # Export to temporary file
            final_clip.write_videofile(
                temp_webm_path,
                codec="libvpx-vp9",
                fps=params['fps'],
                ffmpeg_params=["-pix_fmt", "yuva420p"],  # keeps alpha channel
                preset="ultrafast"
            )

            final_clip = final_clip.resized(height=512)

            # Read the temporary file into memory
            with open(temp_webm_path, 'rb') as f:
                gif_data = f.read()

            # Create BytesIO buffer
            gif_buffer = BytesIO(gif_data)
            gif_buffer.seek(0)

            # Clean up
            final_clip.close()

            return gif_buffer

        except Exception as e:
            print(f"Error creating GIF: {e}")
            raise


okak = okakEditor()
