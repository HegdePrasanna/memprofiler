# Local Installation Steps for memprofiler

1. Clone or download the `memprofiler` package repository to your local machine.
2. Navigate to the `memprofiler` directory:
   ```bash
   cd path/to/memprofiler
   ```
3. Create a virtual environment (optional, but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install the package locally:
   ```bash
   python setup.py install
   ```
5. Verify installation:
   ```bash
   python -c "from memprofiler import profile; print(profile)"
   ```
