package com.example.bank;

/**
 * Represents a simple bank account with basic deposit and withdrawal operations.
 */
public class BankAccount {

    private final String owner;
    private double balance;

    /**
     * Creates a new bank account for the given owner.
     *
     * @param owner          name of the account holder
     * @param initialBalance starting balance (must be non-negative)
     */
    public BankAccount(String owner, double initialBalance) {
        if (initialBalance < 0) {
            throw new IllegalArgumentException("Initial balance cannot be negative");
        }
        this.owner = owner;
        this.balance = initialBalance;
    }

    /**
     * Adds money to the account.
     *
     * @param amount amount to deposit
     */
    public void deposit(double amount) {
        if (amount <= 0) {
            throw new IllegalArgumentException("Deposit amount must be positive");
        }
        this.balance += amount;
    }

    // Withdraws money if enough balance is available
    public boolean withdraw(double amount) {
        if (amount <= 0 || amount > this.balance) {
            return false;
        }
        this.balance -= amount;
        return true;
    }

    public double getBalance() {
        return this.balance;
    }

    public String getOwner() {
        return this.owner;
    }
}