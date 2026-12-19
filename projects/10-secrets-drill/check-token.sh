#!/bin/bash

if [ -z "$DUMMY_TOKEN" ]; then
  echo "TOKEN NOT FOUND"
else
  first_four="${DUMMY_TOKEN:0:4}"
  echo "Token found, starts with: $first_four"
fi
