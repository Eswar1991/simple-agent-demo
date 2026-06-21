from pydantic import BaseModel, Field

class AddArgs(BaseModel):
    """Arguments for adding two numbers."""
    a: float = Field(description="The first number")
    b: float = Field(description="The second number")

class MultiplyArgs(BaseModel):
    """Arguments for multiplying two numbers."""
    a: float = Field(description="The first number")
    b: float = Field(description="The second number")

class PowerArgs(BaseModel):
    """Arguments for raising a base to an exponent."""
    base: float = Field(description="The base number")
    exponent: float = Field(description="The exponent power")
