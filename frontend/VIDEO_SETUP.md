# Video Background Setup Guide

## 📹 How to Add Video Background

The application is now configured to display a video background. Follow these steps to add your video:

### Option 1: Using Your Own Video

1. **Create the videos directory:**
   ```bash
   mkdir public/videos
   ```

2. **Add your video file:**
   - Place your video file in `public/videos/`
   - Recommended name: `background.mp4` or `background.webm`
   - Supported formats: MP4, WebM

3. **Video Requirements:**
   - Resolution: 1920x1080 (Full HD) or higher
   - Duration: 10-30 seconds (will loop automatically)
   - File size: Keep under 10MB for faster loading
   - Content: Port/maritime scenes, ocean waves, ships, etc.

### Option 2: Using Free Stock Videos

**Recommended Sources:**
- **Pexels Videos**: https://www.pexels.com/videos/
- **Pixabay Videos**: https://pixabay.com/videos/
- **Videvo**: https://www.videvo.net/

**Search Keywords:**
- "ocean waves"
- "port harbor"
- "cargo ship"
- "maritime"
- "sea"
- "shipping containers"

**Example Downloads:**
1. Go to Pexels: https://www.pexels.com/videos/
2. Search for "ocean waves" or "port"
3. Download video (choose 1920x1080 resolution)
4. Rename to `background.mp4`
5. Place in `public/videos/` folder

### Option 3: Temporary Placeholder

If you don't have a video yet, you can use a solid color or gradient as fallback:

**Update `App.jsx`:**
```jsx
{/* Fallback gradient background */}
<div className="absolute inset-0 bg-gradient-to-br from-emerald-900 via-teal-800 to-cyan-900"></div>
```

### File Structure

```
frontend/
├── public/
│   └── videos/
│       ├── background.mp4    ← Your video here
│       └── background.webm   ← Optional WebM version
├── src/
│   └── App.jsx              ← Video background configured here
```

### Video Optimization Tips

1. **Compress your video:**
   - Use HandBrake or FFmpeg to reduce file size
   - Target bitrate: 2-4 Mbps

2. **Convert to WebM (optional but recommended):**
   ```bash
   ffmpeg -i background.mp4 -c:v libvpx-vp9 -b:v 2M background.webm
   ```

3. **Create multiple resolutions:**
   - Desktop: 1920x1080
   - Mobile: 1280x720 (optional)

### Current Configuration

The video background is set up with:
- ✅ Auto-play on page load
- ✅ Continuous loop
- ✅ Muted (required for auto-play)
- ✅ Dark overlay (40% opacity) for text readability
- ✅ Responsive sizing (covers full screen)
- ✅ Fixed position (stays in place while scrolling)

### Customization

**Adjust overlay darkness** in `App.jsx`:
```jsx
{/* Change bg-black/40 to adjust opacity (0-100) */}
<div className="absolute inset-0 bg-black/40"></div>
```

**Change video playback speed:**
```jsx
<video
  autoPlay
  loop
  muted
  playsInline
  playbackRate={0.75}  // Add this for slower playback
  className="absolute w-full h-full object-cover"
>
```

### Troubleshooting

**Video not showing?**
- Check if video file exists in `public/videos/`
- Verify file name matches the source in `App.jsx`
- Check browser console for errors
- Ensure video format is supported (MP4 H.264 is most compatible)

**Video too large/slow loading?**
- Compress the video file
- Reduce resolution to 1280x720
- Lower the bitrate

**Mobile performance issues?**
- Use a lower resolution video for mobile devices
- Consider using a static image on mobile instead

### Alternative: Use YouTube/Vimeo Video

If you want to use an embedded video:
```jsx
<iframe
  src="https://www.youtube.com/embed/VIDEO_ID?autoplay=1&mute=1&loop=1&controls=0"
  className="absolute w-full h-full object-cover"
  frameBorder="0"
  allow="autoplay; encrypted-media"
/>
```

---

**Need help?** Check the browser console for any error messages.
