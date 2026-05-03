# JWKS Server – Secure Authentication System

## Author
Bibek Sah


# Project Overview

This project implements a secure JWKS-style authentication server with enhanced security features including AES encryption, user registration, password hashing, authentication logging, and rate limiting.

It demonstrates backend security concepts used in real-world authentication systems.


# Features

## AES Encryption (Private Keys)
- Private keys are encrypted before storage using AES (CBC mode)
- Encryption key is loaded from environment variable: