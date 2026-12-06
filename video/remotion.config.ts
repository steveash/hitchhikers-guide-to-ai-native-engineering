import {Config} from '@remotion/cli/config';

// H.264 MP4 at a YouTube-friendly quality. CRF 18 is visually lossless for
// flat motion graphics and keeps a 5-minute episode well under 200 MB.
Config.setVideoImageFormat('jpeg');
Config.setJpegQuality(92);
Config.setCodec('h264');
Config.setCrf(18);
Config.setPixelFormat('yuv420p');
