#!/bin/bash
ffmpeg -i $RTMP_URL -c copy  -segment_time 10 -reset_timestamps 1  -f segment ./processing/A_chunks/%06d.mp4


