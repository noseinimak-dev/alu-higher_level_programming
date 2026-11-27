#!/bin/bash
# Sends a GET request with the X-HolbertonSchool-User-Id header set to 98 and displays the body
curl -s -H "X-HolbertonSchool-User-Id: 98" "$1"
